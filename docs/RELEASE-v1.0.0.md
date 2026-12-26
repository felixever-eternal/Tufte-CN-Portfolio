Tufte-CN-Portfolio 首个版本提供中文课程报告与作品集模板。

- 默认编译引擎：XeLaTeX，使用 latexmk 自动处理目录、引用与参考文献。
- 中文字体：自动检测 SimSun / SimHei / KaiTi；缺失时明确提示并回退 Fandol。支持兼容模式和严格字体缺失验证。
- 目录：全有效宽度、居中黑体标题、黑体一级条目、宋体点线二级条目、右对齐页码，自动独立分页；支持多页、长标题、三级目录与 PDF 书签。
- 保留 Tufte 的非对称布局、旁注、边栏浮动体、正文图、全宽图、西文字体与数学字体逻辑；修正全宽图题高度未预留的问题。
- 包含文字/图文封面、独立可选摘要、双图/三图/矩阵/照片墙、左右图文组合、过程步骤和自评组件。
- 支持 Windows、macOS、Linux 与 Overleaf；CI 使用合法可安装的 Fandol 字体。随 Release 单独提供的 PDF 为 CI 兼容字体版；源码 preview/example.pdf 为本地原版字体预览。

下载 ZIP 后，在根目录执行 `latexmk -xelatex main.tex`。日常只需修改 config.tex、chapters/ 和 images/。详细使用方法与实际预览见 README。

已知限制：照片墙属于一个浮动体，不能跨页自动拆分，应分成多个图组；超出一页高度的长旁注需手动拆分；不同字体模式的字重和换行会有轻微差异；不支持 pdfLaTeX 或 LuaLaTeX；示例产品为概念渲染，未进行实物与安全性能验证。

许可证为 Apache-2.0，保留 Tufte-LaTeX 原始版权声明。未分发私人参考报告或 Windows 字体文件。
