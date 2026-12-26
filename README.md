# Tufte-CN-Portfolio

基于 [Tufte-LaTeX](https://github.com/Tufte-LaTeX/tufte-latex) 的极简中文课程项目报告与作品集模板。A4 竖版、黑白文字、非对称正文、宽边栏与旁注，为材料观察、创意设计、制作过程和作品展示留出空间。

[完整示例 PDF](preview/example.pdf) · [下载正式版本](https://github.com/felixever-eternal/Tufte-CN-Portfolio/releases/latest) · [字体审计](docs/font-audit.md) · [更新记录](CHANGELOG.md)

只需修改 `config.tex`、`chapters/` 和 `images/`，即可开始新的报告。所有预览均由实际 XeLaTeX 编译的 PDF 渲染。示例《折光》是虚构纸灯项目，图像由随附 Blender 脚本生成，为原创三维示意图，非实拍。

## 编译效果

| 封面 | 独立目录 |
| --- | --- |
| ![实际编译的图文封面](preview/cover.png) | ![实际编译的独立全宽目录](preview/contents.png) |

| 正文、旁注与边栏图 | 作品矩阵 |
| --- | --- |
| ![中文正文与旁注](preview/text-layout.png) | ![作品矩阵与独立说明](preview/gallery.png) |

![跨越正文和边栏的全宽图片](preview/fullwidth.png)

## 设计与特性

- 保留上游正文与边栏比例、西文字体逻辑、数学字体、斜体西文标题和克制的留白；中文使用 xeCJK，不加载 CTeX。
- 宋体正文与图表说明、黑体标题、楷体页眉；可自动回退 Fandol，也可启用严格字体模式。
- 封面、可选摘要与目录分别独立成页；目录自动清空前置浮动体，结束后正文从下一页开始，无须手工分页。
- 目录占正文加边栏的全有效宽度，一级无点线、二级有点线，页码右对齐；支持长标题、多页、三级目录与内部超链接。
- 支持标准 chapter、section、subsection、sidenote、marginnote、marginfigure、margintable、figure、figure*、fullwidth、公式、表格、引用和参考文献。
- 提供等比例单图、双图/三图、2×2 矩阵、多行照片墙、左右图文组合、自动步骤和简洁自评组件。
- GitHub Actions 用 Fandol 编译并运行字体、分页、书签、链接与回归测试；标签发布先通过同一套检查。

上游三个文件按固定快照原样保留。中文适配位于 `tufte-cn.cls` 和 `styles/`。全宽图题改为预留实际高度，以避免与图片说明或后续正文重叠。

## 快速开始

1. 使用仓库顶部 **Use this template → Create a new repository** 创建自己的报告仓库。也可选择 **Code → Download ZIP** 后解压；需保留目录结构。
2. 安装带 XeLaTeX、latexmk 和中文宏包的 TeX Live / MacTeX / TinyTeX。
3. 在项目根目录运行：

```sh
latexmk -xelatex main.tex
```

首次编译自动处理目录、交叉引用和 BibTeX。输出为 `main.pdf`。不要只运行一次 XeLaTeX 后就判断目录或引用出错。

最小示例：

```sh
latexmk -xelatex -bibtex- examples/minimal.tex
```

没有参考文献的简短文档可用 `-bibtex-`；正文需引用文献时保留默认编译方式。上游会预读 `.bbl`，缺失参考文献的首次构建可能需要此选项。

## 各平台

**Windows**：安装 TeX Live 或 TinyTeX，确保 `xelatex`、`latexmk` 在 PATH 中。在 PowerShell 切换到解压目录后运行上述命令。系统已安装并可由 XeTeX 检测到 SimSun、SimHei、KaiTi 时自动使用原版模式。不要把系统字体复制进仓库。

**macOS**：安装 MacTeX，重开终端后编译。通常没有这组 Windows 字体，默认会明确提示并采用 Fandol；也可在配置中直接选择 compatible。

**Linux（Debian/Ubuntu）**：

```sh
sudo apt-get update
sudo apt-get install texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-chinese latexmk
latexmk -xelatex main.tex
```

**Overleaf**：将模板 ZIP 上传为新项目，选择 `main.tex` 为主文档，在项目菜单把 Compiler 设为 **XeLaTeX**，重新编译。默认回退 Fandol；建议显式采用 compatible，避免依赖平台系统字体。无需上传 Windows 字体。

TinyTeX 若缺少宏包，可通过其 `tlmgr install` 补装：`tufte-latex titlesec xifthen hardwrap paralist optparams changepage placeins fancyhdr natbib bibentry ragged2e textcase soul microtype xltxtra realscripts booktabs etoolbox needspace xecjk fandol`。原版 Tufte 文件已随仓库提供。

## 配置

`config.tex` 中的 `PortfolioFontOptions` 在加载文档类前读取，其余字段在类加载后应用。

```tex
\providecommand{\PortfolioFontOptions}{fontmode=auto}
\newcommand{\ConfigurePortfolio}{\PortfolioSetup{
  title={我的课程项目}, english-title={My Project},
  subtitle={过程与作品记录}, author={作者},
  student-id={}, class={}, course={课程}, supervisor={}, date={2026},
  cover=text, cover-image={}, abstract={},
  toc-depth=2, numbering=arabic, first-page=1
}}
```

留空的字段不生成信息行。`cover=image` 时设置 `cover-image`，图片在限定宽高内等比例缩放，不裁剪、不拉伸。`abstract={}` 自动省略摘要页。封面隐藏页眉页脚页码，其后从 `first-page` 开始连续编号；可把 `numbering` 改为 roman 等标准 LaTeX 编号形式。

`toc-depth=2` 指“章＋节”，设为 3 再显示小节（如 1.1.1）。章节编号与目录页码自动生成，禁止手工填写目录。模板已经封装分页，只需按 main.tex 顺序调用封面、摘要和目录。

### 字体模式

| 配置 | 行为 |
| --- | --- |
| `fontmode=auto` | 三款系统中文字体全部存在时使用；否则整组回退 Fandol 并发出日志警告 |
| `fontmode=original` | 明确优先使用 SimSun / SimHei / KaiTi；缺失时警告回退 |
| `fontmode=original,strictfonts=true` | 任一系统字体缺失即报错，禁止回退 |
| `fontmode=compatible` | 明确使用 FandolSong / FandolHei / FandolKai |

原版字体由用户自行合法安装。兼容字体通过 TeX Live 提供，仓库不包含字体文件。两种模式的字重与断行可能不同，发布前应检查所选模式的实际 PDF。

上游 XeLaTeX 默认由 fontspec 选择西文；当前基准为 Latin Modern 与 Computer Modern 数学。模板没有自行替换西文。Pagella/Heros/Cursor 的配置属于上游 **LuaLaTeX** 分支，不能照搬到 XeLaTeX。详细依据见[字体审计](docs/font-audit.md)。

## 常用组件

单图的三个必选参数依次为文件、图题、标签；第四个可选参数为补充说明。图题留空时不生成图题或编号。

```tex
\BodyImage{images/front.png}{正文栏图}{fig:body}[可选说明]
\MarginImage{images/detail.png}{边栏图}{fig:detail}
\WideImage{images/hero.png}{全宽图}{fig:wide}
参见图\ref{fig:wide}。
```

双图、三图、矩阵、照片墙共用一个环境。列数设为 2 或 3，继续添加 Photo 即增加行数；图像在网格单元内等比例缩放。单幅说明留空可省略。

```tex
\begin{PhotoGrid}[2]{两列两行图组}{fig:grid}
  \Photo{images/front.png}{正面}
  \Photo{images/side.png}{侧面}
  \Photo{images/top.png}{俯视}
  \Photo{images/detail.png}{细节}
\end{PhotoGrid}
```

照片墙是单个浮动体，不能跨页拆分。过高时拆成多个图组，不要压缩整页字号。原生 figure / figure* / marginfigure 等环境也可以直接使用。

```tex
\ImageText[left]{images/exploded.png}{左图右文}{
  在这里写对应说明。
}{fig:mixed}
% 改为 [right] 即左文右图。

\begin{ProcessStep}{装配定位}[images/frame.png]
  \label{step:assembly}
  在这里写步骤说明。步骤自动编号。
\end{ProcessStep}
参见步骤\ref{step:assembly}。

\begin{Reflection}{改进方向}
  写明问题、证据和下一步验证方法。
\end{Reflection}
```

标准旁注：`\sidenote{编号旁注}`、`\marginnote{无编号旁注}`。上游可用位置偏移参数处理密集旁注，例如 `\sidenote[][2\baselineskip]{内容}`。旁注无法自动跨页，超长段落应拆分；不得仅凭编译成功判断是否重叠。

参考文献在 `references.bib` 中维护，正文可用 natbib 的 `\citep{key}`。本示例为了避免单条参考文献独占一页，在 main.tex 将参考文献标题改为节标题；删除对应 override 即恢复上游独立章节行为。

## 文件结构

```text
main.tex                    编译入口
config.tex                  字体、封面及信息配置
tufte-cn.cls                中文适配入口
tufte-book.cls              原样保留的上游文档类
tufte-common.def / tufte.bst 原样保留的上游文件
styles/                     字体、封面、目录、布局、图文组件
chapters/                   六章完整示例内容
images/                     原创概念渲染图
examples/                   最小示例与兼容模式入口
preview/                    实际编译 PDF 和预览 PNG
tests/run_tests.py          实际编译的回归测试
scripts/                    PDF 检查、预览渲染、Blender 配图重建
docs/                       字体审计、验收记录、发布说明
.github/workflows/          自动构建与经验证后发布
```

## 验证与维护

```sh
python -m pip install PyMuPDF Pillow
python tests/run_tests.py
python scripts/check_pdf.py main.pdf
python scripts/render_preview.py
pdffonts main.pdf
```

测试会实际构建摘要开/关、多页目录、长标题、三级书签、内部链接、图文组件、浮动体隔离、自动字体回退与严格模式报错，并与上游文档类比较西文和数学字体。产物位于忽略的 `build/`。预览脚本逐页渲染后，从实际 PDF 更新 README 图片。

兼容字体完整示例：

```sh
latexmk -xelatex -outdir=build/compatible examples/compatible.tex
python scripts/check_pdf.py build/compatible/compatible.pdf --compatible
```

重新生成原创配图需安装 Blender：

```sh
blender --background --python scripts/render_assets.py -- --output images
```

日常使用不需要 Blender 或 Python；它们只用于素材重建和验证。构建工作流锁定官方 Actions 的提交 SHA，并使用 Node.js 24 运行时；失败时保留字体测试诊断，构建仍明确显示失败。详见 [AGENTS.md](AGENTS.md) 的长期维护规则与 [验收记录](docs/validation.md)。

## 许可证与致谢

模板源码、原创示例及配图采用 [Apache License 2.0](LICENSE)，保留 [NOTICE](NOTICE)。上游版权属于 Kevin Godby、Bil Kleb、Bill Wood；感谢 [Tufte-LaTeX](https://github.com/Tufte-LaTeX/tufte-latex) 提供的排版基础。

xeCJK/fontspec 等安装依赖与 Fandol/Latin Modern 等字体遵循各自上游许可，未作为字体文件打包分发。私有参考报告、真实课程资料、私人照片、系统字体和认证数据不在公开内容中。
