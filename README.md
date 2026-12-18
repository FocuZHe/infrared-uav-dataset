# 红外 YOLO11m 512 无人机检测模型

使用 YOLO11m 检测红外图片和视频中的无人机，输出检测框和置信度。

[模型](models/) · [数据集](datasets/) · [光电模型](https://github.com/FocuZHe/uav-detection-model-dataset)

## 使用的数据集

| 数据来源 | 训练图片 | 数据说明 |
| --- | ---: | --- |
| 红外实拍 | 2,800 张 | [700 张原图和 2,100 张增强图](datasets/images/train) · [YOLO 标签](datasets/labels/train) · [下载压缩包](https://github.com/FocuZHe/infrared-uav-dataset/releases/tag/v1.0.0) |
| Zagreb | 3,157 张 | [原版](https://zenodo.org/records/15633051) · [增强版](https://zenodo.org/records/15633098) |
| Sweden | 1,288 张 | [红外视频抽帧](https://zenodo.org/records/5500576) |
| AMIST2026 | 2,004 张 | [红外多无人机数据集](https://zenodo.org/records/23544070) |
| ThermalUAV2UAV | 2,514 张 | [机载热成像数据集](https://github.com/GabryV00/ThermalUAV2UAV_Dataset) |

训练集共 **11,763 张**，含增强图。仓库只收录自有图片和标签。初始权重来自 [Solawen](https://github.com/solawen/anti-uav-yolov11-det)，使用 [Anti-UAV](https://github.com/ZhaoJ9014/Anti-UAV) 预训练。

## 如何运行

[下载 best.pt](https://github.com/FocuZHe/infrared-uav-dataset/raw/refs/heads/main/models/best.pt)，把它和待检测的图片或视频放在同一文件夹。在这个文件夹打开终端，安装依赖。

```bash
python -m pip install ultralytics==8.3.221
```

把 `photo.jpg` 或 `video.mp4` 换成自己的文件名，任选一条命令运行。带框结果保存在 `runs/detect/` 下。

```bash
yolo predict model=best.pt source="photo.jpg" imgsz=512 rect=True conf=0.25 iou=0.70 save=True
yolo predict model=best.pt source="video.mp4" imgsz=512 rect=True conf=0.25 iou=0.70 save=True
```

如需训练，在仓库根目录运行 `python train.py --device cpu`。请先按 [data.yaml](datasets/data.yaml) 将独立验证图片和标签放到 `datasets/images/val` 和 `datasets/labels/val`。

[代码许可](LICENSE) · [自有数据权利说明](DATA_LICENSE.md) · [Ultralytics 许可](https://www.ultralytics.com/license)

<a id="检测效果"></a>

## 红外 YOLO11m 512 模型检测效果

**置信度阈值为 0.25（25%）。** 下方的命中、漏检、误检、精确率、召回率和 F1 都按这个阈值统计。预测框与标注框的重合度（IoU）至少达到 0.50 才算命中。

mAP50 和 mAP50-95 综合多个置信度阈值计算。命令中的 `iou=0.70` 用于去除重复框。

在 349 张留出测试图片中，模型找到了 367 个目标中的 275 个，漏检 92 个，误检 126 个。

### 总体得分

分数越高越好。mAP50-95 对框的位置和大小要求更严格。

| 评估集合 | mAP50 | mAP50-95 |
| --- | --- | --- |
| 开发集 | 86.72% | 44.81% |
| 来源组留出测试集 | 73.94% | 40.04% |
| 训练样本抽查 | 96.09% | 67.74% |

### 各集合检测结果

精确率看画出的框有多少是对的，召回率看实际目标找到了多少。

| 集合 | 图像 | 标注目标 | 预测框 | 命中 TP | 误检 FP | 漏检 FN | 精确率 | 召回率 | F1 | 负样本出框数 / 负样本数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [留出测试集](reports/test.json) | 349 | 367 | 401 | 275 | 126 | 92 | 68.58% | 74.93% | 71.61% | 35/113（30.97%） |
| [开发集](reports/dev.json) | 142 | 195 | 208 | 163 | 45 | 32 | 78.37% | 83.59% | 80.89% | 3/19（15.79%） |
| [训练抽查](reports/train_sample.json) | 588 | 608 | 640 | 571 | 69 | 37 | 89.22% | 93.91% | 91.51% | 12/97（12.37%） |

### 留出测试集分来源结果

| 来源 | 图像 | 标注目标 | 预测框 | 命中 TP | 误检 FP | 漏检 FN | 精确率 | 召回率 | F1 | 负样本出框数 / 负样本数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AMIST2026 | 108 | 215 | 221 | 154 | 67 | 61 | 69.68% | 71.63% | 70.64% | 13/24（54.17%） |
| Sweden | 96 | 32 | 43 | 29 | 14 | 3 | 67.44% | 90.62% | 77.33% | 4/64（6.25%） |
| Zagreb | 145 | 120 | 137 | 92 | 45 | 28 | 67.15% | 76.67% | 71.60% | 18/25（72.00%） |

### 自有设备拍摄的原视频

置信度阈值为 0.25 时，全片 16,774 帧中有 96.97% 的画面至少有一个框。框是否画对，需要对照标注判断。

| 每帧预测框数 | 帧数 | 占全部帧 |
| --- | ---: | ---: |
| 0 | 509 | 3.03% |
| 1 | 16,153 | 96.30% |
| 2 | 100 | 0.60% |
| 3 | 12 | 0.07% |

### 原视频中有标注的 700 帧

模型在 687 帧中找对了目标（98.14%）。这 700 帧参与过训练，不能用这个比例估计新视频的效果。

| 检测结果 | 帧数 | 占标注帧 |
| --- | ---: | ---: |
| 单框且命中 | 678 | 96.86% |
| 命中并有额外框 | 9 | 1.29% |
| 有框但未达到匹配阈值 | 3 | 0.43% |
| 未出框 | 10 | 1.43% |
