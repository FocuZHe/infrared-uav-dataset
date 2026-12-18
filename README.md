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

**置信度阈值为 0.25（25%）。** 表中的精确率、召回率和下方的误报率都按这个阈值统计。预测框与标注框的重合度（IoU）至少达到 0.50 才算命中。

AP50 综合多个置信度阈值计算。命令中的 `iou=0.70` 用于去除重复框。

| 测试集 | 图片数 | 精确率 | 召回率 | AP50 |
| --- | ---: | ---: | ---: | ---: |
| AMIST2026 | 108 | 69.68% | 71.63% | 70.25% |
| Sweden | 96 | 67.44% | 90.62% | 91.27% |
| Zagreb | 145 | 67.15% | 76.67% | 79.58% |
| **全部（含负样本）** | **349** | **68.58%** | **74.93%** | **73.94%** |

113 张没有无人机的测试图片中有 35 张触发误报，图片误报率为 **30.97%**。分来源 AP50 由 CPU 复测，整体 AP50 沿用[原测试报告](reports/test.json)。
