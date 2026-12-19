# media-dedup-remix

图片/视频去重二创工具：翻转、换裁切、调色温/饱和/对比、颗粒、暗角、清 EXIF/元数据，
并用感知哈希（pHash）自查成品与原图、已发素材的相似度。默认输出 1080x1440，适配小红书图文 3:4。

## 依赖

- Python 3 + Pillow：`pip install Pillow`
- 视频处理需要 ffmpeg（系统安装）

## 用法

图片：

```bash
python3 scripts/dedup_remix.py input.jpg output.jpg --seed 3
python3 scripts/dedup_remix.py input.jpg output.jpg --seed 4 --against ./published/
```

- `--seed` 决定翻转、裁切位置与调色参数；同一素材发不同平台时换 seed 重新生成。
- `--against` 指向已发图片目录，输出成品与每张已发图的 pHash 距离（/64，越大越不像）。

视频：

```bash
python3 scripts/dedup_remix.py input.mp4 output.mp4 --seed 2
```

视频走 ffmpeg：hflip（偶数 seed）+ crop + eq 调色 + noise 颗粒 + vignette 暗角 + 清元数据，音频 copy。

## 说明

本工具只做素材的二次创作加工与相似度自查，不含任何账号信息。
