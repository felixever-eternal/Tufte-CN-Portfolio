% SPDX-License-Identifier: Apache-2.0
\NeedsTeXFormat{LaTeX2e}[2020/10/01]
\ProvidesClass{tufte-cn}[2026/12/26 v1.0.0 Chinese Tufte portfolio]
\RequirePackage{iftex}
\ifXeTeX\else
  \ClassError{tufte-cn}{XeLaTeX is required}{Compile with latexmk -xelatex main.tex.}
\fi
\RequirePackage{kvoptions}
\SetupKeyvalOptions{family=TCN,prefix=TCN@}
\DeclareStringOption[auto]{fontmode}
\DeclareBoolOption[false]{strictfonts}
\DeclareDefaultOption{\PassOptionsToClass{\CurrentOption}{tufte-book}}
\ProcessKeyvalOptions*
\LoadClass[a4paper,oneside,openany,notoc]{tufte-book}
\RequirePackage{etoolbox}
\RequirePackage{graphicx,booktabs,needspace}
\RequirePackage{styles/fonts}
\RequirePackage{styles/layout}
\RequirePackage{styles/cover}
\RequirePackage{styles/contents}
\RequirePackage{styles/components}
\endinput
