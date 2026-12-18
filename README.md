# 红外无人机数据集与 YOLO11m 模型

本仓库发布作者自有红外视频提取的 **700 张原图、2,100 张增强图、对应 YOLO 标签和最新微调模型**。其他参与训练的公开数据仅提供来源链接，文件不随本仓库分发。

## 下载

所有大型文件位于 [v1.0.0 Release](https://github.com/FocuZHe/infrared-uav-dataset/releases/tag/v1.0.0)。

| 文件 | 内容 |
| --- | --- |
| `best.pt` | 最新 YOLO11m 单类检测模型，类别 `0 = uav` |
| `own-original-700.zip` | 自有700张原图及标签 |
| `own-augmentation-flip-700.zip` | 水平翻转增强700张及标签 |
| `own-augmentation-photo-700.zip` | 亮度、对比度及噪声增强700张及标签 |
| `own-augmentation-affine-700.zip` | 小幅仿射变换增强700张及标签 |
| `SHA256SUMS.txt` | 所有下载文件的 SHA-256 |

四个 ZIP 可解压到同一数据目录，使用 `images/train/` 和 `labels/train/` 结构。每张图像对应一个同名 `.txt` 标签，格式为 `class x_center y_center width height`，坐标归一化至 0 到 1。清单见 [own-manifest.csv](own-manifest.csv)。

## 训练数据配比

| 来源 | 训练条目 | 占比 |
| --- | --- | --- |
| 自有原图及增强 | 2,800 | 23.803% |
| Zagreb | 3,157 | 26.838% |
| Sweden | 1,288 | 10.950% |
| AMIST2026 | 2,004 | 17.037% |
| ThermalUAV2UAV | 2,514 | 21.372% |
| 合计 | 11,763 | 100% |

开发集142张，来源分组留出测试集349张。自有数据占训练条目超过20%。增强条目来自700张原图，增加后的条目数不代表独立拍摄场景数量。

## 公开数据来源

- Zagreb Thermal drone detection dataset 的[原版](https://zenodo.org/records/15633051)和[增强版](https://zenodo.org/records/15633098)。实验记录标注 CC BY 4.0。增强版不同目录存在相同原始根，实验按来源组重新分割，仅选训练组变体。
- Sweden [Drone Detection and Classification using Machine Learning and Sensor Fusion](https://zenodo.org/records/5500576)。Zenodo 标为 other-open，作者仓库 LICENSE 为 CC0 1.0，每视频最多抽取4帧，以视频为组分割。
- [AMIST2026 IR Multi-Drone Dataset](https://zenodo.org/records/23544070)。实验记录标注 CC BY 4.0，每片段最多12帧，地点D留出，异常标注片段排除。
- [ThermalUAV2UAV Dataset](https://github.com/GabryV00/ThermalUAV2UAV_Dataset)。仓库标注 MIT，只使用其训练子集2,514张。此数据为机载热像视角。

请阅读原发布页的最新使用条款，引用时按各作者要求署名。本仓库不重新授予上述数据的许可。公开包不包含这些来源的图像和标签。

## 模型与结果

模型为 Ultralytics YOLO11m。红外初始化权重来源为 [Solawen 的 Anti-UAV YOLO11 项目](https://github.com/solawen/anti-uav-yolov11-det)，其 README 提供红外权重并声明 MIT，仓库未提供独立 LICENSE 文件。上游使用 [Anti-UAV](https://github.com/ZhaoJ9014/Anti-UAV) 预训练数据。本仓库未重新分发初始权重或 Anti-UAV 原始数据，也未独立核验该预训练数据的授权链，商业使用前应向相关权利人确认。

实际训练为先 CPU 3轮，再从 CPU 最佳权重新建优化器进行 GPU 17轮加训。公开模型为 GPU 加训第13轮选出的最佳权重。关键设置为 `imgsz=512`、`batch=8`、`freeze=10`、`AdamW`、`lr0=0.00015`、`amp=False`、`seed=42`。

| 评估集合 | mAP50 | mAP50-95 |
| --- | --- | --- |
| 开发集 | 86.72% | 44.81% |
| 来源组留出测试集 | 73.94% | 40.04% |
| 训练样本抽查 | 96.09% | 67.74% |

原始评估摘要见 [reports](reports)。训练抽查用于检查拟合程度。全部自有图像及其增强版本均参与了该模型的训练，因此尚无自有设备独立场景的测试结果。700张标签由模型预标注及视觉补框生成，历史记录未确认完成全量人工复核，可能存在标注噪声。

发布前仅清理了模型 pickle 元数据中的本机服务器路径，所有张量存储记录保持逐字节一致。文件 SHA-256 因元数据变化而改变，映射见 [model-publication.json](model-publication.json)，评估报告保留原始权重散列。

## 使用

```bash
pip install -r requirements.txt
python infer.py --weights best.pt --source your-video.mp4 --conf 0.25 --device cpu
```

GPU 推理可指定 `--device 0`。`0.25` 是推理置信度过滤阈值，可以按漏检和误报需求调整。

```bash
python train.py --weights best.pt --data your-mixed-data.yaml --device 0 --epochs 17
```

训练脚本沿用 GPU 加训超参数，可用于进一步微调。它不会自动下载外部数据，也无法仅用本仓库文件复现混合训练指标。准备新的评估集时，请保留独立视频或场景，并确保同源帧及其增强版本不跨训练与评估集合。本发布不把已参与训练的自有图像重新划分为独立测试集。

## 许可与限制

本仓库发布代码采用 AGPL-3.0，见 [LICENSE](LICENSE)。YOLO 组件和派生模型保留 [Ultralytics 的许可要求](https://www.ultralytics.com/license)。初始化权重的上游说明见前文，不主张本仓库可消除任何上游限制。

自有图像和标签的权利单独保留，见 [DATA_LICENSE.md](DATA_LICENSE.md)。公开下载不等于授予再分发、商业使用或其他开放许可。请先联系仓库所有者取得相应许可。

本模型为实验性成果，存在漏检和误报，尚未验证实际设备实时性能，不应用于未经验证的安全关键决策。
