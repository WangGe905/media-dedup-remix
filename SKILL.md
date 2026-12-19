# media-dedup-remix 图片/视频去重二创

用途：图文/跨平台视频配图配片时，用免费图库或自有素材，
去重二创后匹配平台尺寸，图上不加文字。

流程：
1. 找图：免费图库优先（如 Pexels），主题贴内容。
2. 二创：scripts/dedup_remix.py，翻转（偶数 seed）、换裁切位置、调色温/饱和/对比/亮度、
   加颗粒、暗角、清 EXIF，统一 1080x1440（小红书 3:4）。
3. 自查：pHash 比对原图与成品、与已发图库比对，距离越大越不撞；太近就换 seed 重跑。
4. 视频：同脚本走 ffmpeg，hflip+crop+eq+noise+vignette+清元数据，音频 copy。
5. 跨平台同一素材必须换 seed 重新二创，不原样照搬。

命令：python3 scripts/dedup_remix.py 原图 成品.jpg --seed N --against 已发图目录

参考：GitHub 去重检测 idealo/imagededup、qarmin/czkawka（只查重复，不做二创）。
