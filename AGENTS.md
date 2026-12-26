# Tufte-CN-Portfolio 维护规则

- 保留 Tufte 的非对称正文、宽边栏、留白、原版西文标题与字体逻辑。不得加入彩色标题、卡片、边框或不必要装饰。
- 中文规范：正文、旁注及图表说明用宋体；标题和目录一级条目用黑体；页眉用楷体；目录二级条目用宋体。兼容模式使用 Fandol，必须明确记录差异。
- 上游 XeLaTeX 默认字体以实际基准编译为准。不要把 LuaLaTeX 分支中的 Pagella/Heros/Cursor 配置移到 XeLaTeX，也不要自行调用 setmainfont、setsansfont、setmonofont 或更换数学字体。
- 封面、可选摘要、目录各自独立分页。tableofcontents 必须自动清空前置浮动体并在结束后分页，不能让使用者手动补 clearpage。不制造奇偶页空白。
- 不得未经要求改变目录字号、缩进、点线及视觉层级。目录使用正文加边栏的全宽；长标题须为页码留出空间。
- 不直接修改三个上游文件。适配放入 styles/。更新上游须记录 commit、版权与兼容测试。
- 每次样式或功能修改后必须实际执行 latexmk -xelatex main.tex。功能修改需执行 python tests/run_tests.py；重要视觉修改须逐页渲染检查并更新 preview/。
- 功能与配置修改需更新 README；版本变更需更新 CHANGELOG。发布稳定版本前，功能、字体、分页、视觉检查和 Actions 都必须通过。
- 不提交私人报告、姓名学号、私人照片、系统字体、令牌、密钥、浏览器数据或本地编译日志。暂存前检查文件列表和 PDF 元数据。
- 示例为虚构纸灯项目；图像是原创三维示意图，必须保留此说明，不能伪称实物或真实测试。
- 不擅自改变仓库所有者、公开状态或其他仓库。仓库账号操作必须先从 Microsoft Edge 当前配置文件核验登录用户名，再核对 CLI 的 gh auth status 和 gh api user --jq .login。不得用 Chrome 或其他连接账号替代。
- 遵循 Apache-2.0，保留 LICENSE、NOTICE 和上游致谢。不得分发 Windows 商业字体。
- 采用语义化版本；未通过关键检查时只允许明确标注的预发布，不能宣称稳定版。
