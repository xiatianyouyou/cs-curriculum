# Lecture 4 — Data Wrangling 练习记录（2026-12-15）

驱动脚本：`../run_lecture03_04.py`，完整输出：`../lecture03-editors/run-log.txt`。

1. regexone 是交互式网页，改做本地等价正则练习并断言：锚点/字符类、
   捕获组与贪婪匹配陷阱（用户名就叫 "Disconnected from" 也能正确提取）、
   邮箱形、日期重排 `2026-12-15 -> 15/12/2026`。
2. 本机没有 /usr/share/dict/words，用免费词表 dwyl/english-words
   words_alpha.txt（370,105 词，CRLF 行尾，要先 `tr -d '\r'`，否则末两字母
   被 \r 吃掉一位——实测踩过）。含至少三个 a 且不以 's 结尾（该词表无撇号）：
   **10,023** 个；最常见末两字母 al(1225)、ia(1023)、an(849)；
   末两字母组合共出现 **185/676** 种，未出现的 491 种清单在 run-log.txt。
   管道：`awk -Fa 'NF-1>=3'` 数 a 的个数。
3. `sed ... input.txt > input.txt` 危险原因：shell 在 sed 启动前就用 `>`
   把文件截断为 0 字节（实测 wc -c = 0），与 sed 无关，任何程序都一样；
   原地修改用 `sed -i`（实测通过）。
4. 启动时间：本 VM journal 只有 1 次启动，`Startup finished in 1.892s`，
   所以 avg=median=max=1.892s（样本量 1，如实标注；凑不满十次启动）。
5. 三次启动间不共享的日志行：真实 journal 只有 1 次启动，无从比较；
   管道（去时间戳 → sort | uniq -c → 删 count==3）在 synthetic-boots/
   三份合成日志上验证通过，正确挑出只出现 1–2 次的行。
6. 在线数据集 datasets/glacier-mass-balance 的 glaciers.csv（curl/git 获取）：
   两列数值用 awk 提取，mass balance min=-29.738、max=0；
   sum(balance)=-733.008、sum(observations)=3073、差=-3806.008。
