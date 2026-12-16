【12.12】【当天任务】

1. 我做了什么：在 D:\dsh workplace\project\ros2-trajectory-tracking 建仓库，
   5 个目录 + README 骨架 + .gitignore + env-log.md，首次提交
2. 命令：git init /git add ./git commit -m "chore: init repo skeleton and environment log"
3. 输出：git log 显示 1 条 commit，hash 为d698fbed31a6d662b74b1bcbe9eed91642496508；ls 显示 6 项
   （README.md  docs/ src/ config/ scripts/ data/）
4. 卡点与疑惑：无，不明确.gitignore 里 build/ 为什么要加斜杠；scripts是做什么的；
5. 明天的计划：让wsl里能够出现一个能跑的Ubuntu 24.04, 并用lsb_realease -a证明



【12.13】【当天任务】

1. 我做了什么：修正D1汇报并检查D1是否完成；
2. 命令：
   cd "D:\dsh workplace\project\ros2-trajectory-tracking"
   git log --oneline
   Get-ChildItem -Force -Name

wsl --update
wsl --install -d Ubuntu-24.04

wsl --set-default Ubuntu-24.04
wsl -l -v

Ubuntu 窗口:
sudo apt update
sudo apt install -y build-essential cmake git curl python3-pip
lsb_release -a
cmake --version
python3 --version
3. 输出：Get-ChildItem -Force -Name成功显示README.md  .gitignore docs/ src/ config/ scripts/ data/
wsl --update成功将WSL更新到3.0.5
wsl --install -d Ubuntu-24.04成功下载Ubuntu-24.04，并设置用户名为：dev 
wsl --set-default Ubuntu-24.04
wsl -l -v显示Ubuntu-24.04 前面有个 *，STATE 为 Running，VERSION 为 2；docker-desktopSTATE 为 Stopped ，VERSION 为 2
Ubuntu 窗口:最终显示Ubuntu 24.04.5 LTS ；cmake version 3.28.3；Python 3.12.3
4. 卡点与疑惑：无
5. 明天的计划：完成 ROS2 Jazzy 安装，用 talker/listener 双终端同步收到 Hello World: N 作为凭证；若下载 <500KB/s 则切清华镜像。


【12.14】
我做了什么：安装了ROS2 Jazzy并通过双终端talker/listener验证通信
关键命令：
sudo apt install -y ros-jazzy-desktop

ros2 run demo_nodes_cpp talker
ros2 run demo_nodes_py listener
ros2 node list && ros2 topic list

输出：![](../images/d3-talker-listener.png)

```
git add -A
git commit -m "chore: install ROS2 Jazzy and verify pub/sub"
```

这两行一般是配套出现吗，第一行是将当前所有改动放入暂存区，第二行是对本次操作标签并放入git本地仓库，我理解对吗

D4计划：自己写一个 Python 发布者节点，发正弦波，用 `ros2 topic echo` 能看到，并且代码是你自己敲的。


【12.14_2】
1. 我做了什么：创建sine_node节点，以10hz发布0.5hz正弦波到/sine 话题，并在另一个终端中用ros2 topic echo/sine看到数据
2. 关键命令： 
建包：
cd "/mnt/d/dsh workplace/project/ros2-trajectory-tracking/src"
source /opt/ros/jazzy/setup.bash
ros2 pkg create --build-type ament_python --license Apache-2.0 sine_publisher

注册入口
entry_points={
    'console_scripts': [
        'sine_node = sine_publisher.sine_node:main',
    ],
},

ROS2 发布消息的三行固定套路
msg = Float64()
msg.data = value
self.pub.publish(msg)

3. 输出
![](../images/D4_1.png)
![](../images/D4_2.png)

4. 疑惑：
biuld(编译中间产物（CMake/中间文件）) install(最终可 source 的东西) log(每次构建的详细日志) 文件夹是什么时候建立的——colcon build
5. D5计划：
写订阅者节点