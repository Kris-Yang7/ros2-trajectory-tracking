# ROS2 + Gazebo 轨迹跟踪仿真（WIP）

## 1. 这个项目是什么

本项目旨在ROS2+Gazebo平台上搭建小车轨迹跟踪仿真，跑通“感知->控制->执行”的完整链路，对比PID 与MPC的跟踪效果。

目前已经完成了W1：ROS2 Jazzy与python/c++节点跨语言通信，并开始W2：并开始 W2：Gazebo Harmonic 空世界、自建差速小车模型（URDF + DiffDrive 插件），/clock、/cmd_vel、/odom 已通过 ros_gz_bridge 打通。

目前主要工作包括：以10Hz发布0.5Hz的sine正弦波并成功订阅

## 2. 环境要求

| 组件   | 版本                              | 说明              |
| ------ | --------------------------------- | ----------------- |
| Ubuntu | 24.04.5 LTS                       | WSL2              |
| ROS2   | Jazzy（ros-jazzy-desktop 0.11.0） |                   |
| colcon | apt 安装                          |                   |
| Gazebo | Harmonic 8.15.0                   | 已安装，W2 接入中 |

## 3. 快速开始

```bash
cd ros2-trajectory-tracking
colcon build --symlink-install
source install/setup.bash
ros2 run sine_publisher sine_node         # 终端 A
# 新开终端，同样先 source
ros2 run cpp_sine_listener sine_listener  # 终端 B
```

预期：终端 B 每 0.1 秒打印 `[cpp_sine_listener]: 0.xxxx`，值在 -1~1 之间周期变化。

## 4. 当前节点与话题

| 包                | 可执行          | 语言   | 作用                               |
| ----------------- | --------------- | ------ | ---------------------------------- |
| sine_publisher    | sine_node       | Python | 10 Hz 发布 0.5 Hz 正弦到 /sine     |
| sine_publisher    | sine_subscriber | Python | 订阅 /sine，日志打印               |
| cpp_sine_listener | sine_listener   | C++    | 订阅 /sine，日志打印（跨语言验证） |

话题：/sine，类型 std_msgs/Float64

## 5. 目录结构

```
ros2-trajectory-tracking/
├── .vscode/ 
├── docs/                  # 环境基线 env-log.md、日报 reports/
├── src/
│   ├── sine_publisher/    # Python 发布/订阅
│   └── cpp_sine_listener/# C++ 订阅
├── config/
├── scripts/
├── data/                  # 预留：参数、实验脚本、记录               
├── models/
    ├── diff_bot.urdf      # 差速小车模型
├── README.md
├── .gitattributes
└── .gitignore
```

## 6. 已知问题

| 问题                               | 现象                                                    | 处理                                                         |
| ---------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------ |
| ROS apt 签名密钥过期（2025-06-01） | `EXPKEYSIG F42ED6FBAB17C654` / repository is not signed | 从 raw.githubusercontent 重取 ros.key（已续期至 2030-06-01） |
| 境外 CDN 不可达                    | `curl: (35)` / `(56)`，速度为 0                         | 开 VPN；apt 源改清华镜像                                     |

## 7. 路线图 / 当前状态

W1 完成：ROS2环境 + Python/C++ 节点通信
W2 计划：Gazebo 差速小车
