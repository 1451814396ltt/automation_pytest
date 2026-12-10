./run_tests.sh -k get_menu                              # 只跑名字带 get_menu 的用例
./run_tests.sh cases/test_orbit_api.py::test_get_menu   # 只跑单个用例
./run_tests.sh -s                                       # 想在终端看 print 输出
./run_tests.sh                                          # 运行整个自动化用例并生成新报告
pip freeze > requirements.txt                           # 将当前环境所有已安装的包记录进requirements.txt文件
pip install -r requirements.txt                         # 安装依赖文件
