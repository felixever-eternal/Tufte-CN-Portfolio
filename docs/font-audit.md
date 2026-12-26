# 字体与上游审计

私有参考报告仅在本地检查，没有进入仓库。检查使用 PyMuPDF 的字体资源和逐行 span 信息，并与页面渲染交叉核对。

| 角色 | 参考样本实际字体 | 本项目原版模式 | 兼容模式 |
| --- | --- | --- | --- |
| 中文正文、图表说明 | SimSun | SimSun | FandolSong |
| 中文章、节标题 | SimHei | SimHei | FandolHei |
| 目录标题、一级条目 | SimHei | SimHei | FandolHei |
| 目录二级条目 | SimSun | SimSun | FandolSong |
| 中文页眉 | KaiTi | KaiTi | FandolKai |
| 中文旁注 | 参考样本未提供 Tufte 旁注 | 按任务规范用 SimSun | FandolSong |

参考目录标题约 17.2 pt，条目约 12 pt；二级条目基线间距约 18 pt，一级条目之间有约 12 pt 的额外间距。原参考目录使用整个普通正文宽度；本项目保留层级、点线及字体，映射到 Tufte 的正文加边栏有效宽度。目录独立分页是对参考样本的明确修正。

参考西文主要为 Latin Modern Roman，数学含 Computer Modern。西文字体不直接照搬参考样本，而遵守上游所选引擎的默认逻辑。

## XeLaTeX 与 LuaLaTeX 的区别

上游固定为 commit `efb8c8e836890bad71fb5834acdd316ebde6db12`。`tufte-common.def` 的 XeLaTeX 分支加载 xltxtra/fontspec，没有显式选择 Pagella。Pagella/Heros/Cursor 与 OldStyle 选项位于 **LuaLaTeX** 分支；非 Unicode 引擎分支才按条件加载 mathpazo/helvet/beramono。

本项目不调用任何西文字体选择命令，不使用 CTeX。当前 TeX Live 2026 的实际 XeLaTeX 基准结果是 Latin Modern Roman/Sans/Mono，数学是 Computer Modern。它们是该引擎下上游的实际默认，并非本地化时自行替换。

`tests/run_tests.py` 分别编译原版 tufte-book 与 tufte-cn，比较 Roman、Sans、Mono 和三组数学字体的 `fontname` 输出。此比较随安装环境执行，避免把某个 TeX Live 版本的字体名硬编码为唯一正确结果。

## 字体模式

auto：只有宋体、黑体、楷体全部可用时才采用原版模式，否则整组回退 Fandol，并发出 PackageWarning。original：优先尝试同一组字体；缺失时遵循相同显式回退策略。增加 strictfonts=true 时，原版字体缺失会直接报错。compatible：用户明确选择 Fandol，不进行系统字体探测后的替代。

不嵌入伪斜体中文：中文标题使用黑体字形，西文保留上游斜体；正文中文斜体映射到同一宋体字形。系统宋体没有独立粗体，原版模式的中文粗体也保留宋体；兼容模式可使用 Fandol 自带粗体，因而字重存在差异。

公开分发仅包含示例 PDF 中的正常子集嵌入，不包含字体安装文件。字体安装和使用仍由用户自己的有效授权及字体许可决定。
