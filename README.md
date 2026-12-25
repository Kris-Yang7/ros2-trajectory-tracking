# ROS2 + Gazebo 差速小车轨迹跟踪仿真

本项目在 ROS2 + Gazebo 仿真环境中实现差速小车的轨迹跟踪，目标跑通“感知 → 控制 → 执行”的完整链路，并对比 PID 与 MPC 的跟踪性能。

## 当前状态

| 阶段 | 状态 | 内容 |
| ---- | ---- | ---- |
| W1 | 完成 | ROS2 Jazzy 环境；Python 发布/订阅节点与 C++ 订阅节点（跨语言验证） |
| W2 | 完成 | Gazebo Harmonic 差速小车（自建 URDF + DiffDrive 插件）；单命令 launch；`/odom` 圆轨迹记录、统计与绘图 |
| W3 | 完成 | 参考圆与误差定义（纯函数）；感知节点 `/tracking_error`；误差记录与误差曲线 |
| W4 | 进行中 | PID 控制器接入（`controller_node` 尚未提交） |
| W5–W8 | 计划 | MPC 对比、故障注入、两车编队与时延补偿、工程化整理与展示 |

> 交接文档（项目现状、关键约定、下一步任务、已知陷阱）：[docs/HANDOVER.md](docs/HANDOVER.md)

## 环境要求

| 组件     | 版本                                | 说明                 |
| ------ | --------------------------------- | ------------------ |
| Ubuntu | 24.04.5 LTS                       | WSL2               |
| ROS2   | Jazzy（ros-jazzy-desktop 0.11.0）   |                    |
| Gazebo | Harmonic 8.15.0（ros-jazzy-ros-gz） |                    |
| colcon | apt 安装                            |                    |
| Python | 3.12.3                            | 需 numpy、matplotlib |
| C++    | g++（build-essential）              | W1 的 C++ 节点使用      |

## 快速开始

先构建（必须在仓库根目录执行）：

```bash
cd ros2-trajectory-tracking
colcon build --symlink-install
```

每个新终端都需要 source 一次：

```bash
source install/setup.bash
```

### 1) 仿真 + 固定圆轨迹（W2）

**终端 A**：启动 Gazebo 空世界、差速小车和 ros_gz_bridge。

```bash
ros2 launch launch/sim.launch.py
```

> 注意：Gazebo 启动后默认是暂停的（底部显示 `0.00%`），要点一下 ▶ 让它运行。

**终端 B**：以 v = 0.2 m/s、ω = 0.4 rad/s 画圆（半径 0.5 m、周期 5π ≈ 15.71 s）。

```bash
ros2 run tracking_sim circle_driver
```

**终端 C**：订阅 `/odom` 并写入 `data/odom_log.csv`。

```bash
ros2 run tracking_sim odom_recorder
```

运行一段时间（建议 20 秒以上）后按 Ctrl+C 依次停止 circle_driver 和 odom_recorder，然后在仓库根目录画图并统计：

```bash
python3 scripts/plot_odom.py
```

预期输出（平均半径应接近 0.5 m、周期应接近 15.7 s；下面是一次 119.8 s 运行的实测示例）：

```
半径统计：mean=0.499, std=0.013, min=0.481, max=0.519
总转角：47.928 rad，圈数：7.628，时长：119.820 s，周期：15.708 s
```

并生成 `docs/images/w2_circle_trajectory.png`。

> `data/odom_log.csv` 是运行时生成的，已被 `.gitignore` 忽略；`odom_recorder` 和 `plot_odom.py` 都使用相对路径，需要在仓库根目录运行。circle_driver 停止发布后小车仍会继续行驶（DiffDrive 插件没有指令超时）。

### 2) 跟踪误差记录与曲线（W3）

在终端 A（仿真）与终端 B（circle_driver）运行的同时：

**终端 C**：感知节点，订阅 `/odom`，计算横向误差 e_y 与航向误差 e_psi，发布 `/tracking_error`。

```bash
ros2 run tracking_sim tracking_error
```

**终端 D**：记录 `/tracking_error` 到 `data/error_log.csv`。

```bash
ros2 run tracking_sim error_recorder
```

运行一段时间后按顺序停止（先停 error_recorder，再停 circle_driver 与仿真），然后：

```bash
python3 scripts/plot_error.py
```

预期输出（当前为开环圆 = 参考圆，误差只在数值噪声量级）：

```
RMSE e_y: 6.531e-11 m
RMSE e_psi: 1.141e-10 rad
saved docs/images/w3_tracking_error.png
```

注意：`error_recorder` 的时间戳来自节点系统时钟（当前未启用 `use_sim_time`）。

### 3) W1 通信验证（sine demo）

```bash
ros2 run sine_publisher sine_node         # 终端 A：10 Hz 发布 0.5 Hz 正弦到 /sine
ros2 run cpp_sine_listener sine_listener  # 终端 B：C++ 订阅者
```

预期：终端 B 每 0.1 秒打印 `[cpp_sine_listener]: 0.xxxx`，数值在 -1~1 之间周期变化。

## 节点与话题

### 节点

| 包                 | 可执行             | 语言     | 作用                                         |
| ----------------- | --------------- | ------ | ------------------------------------------ |
| sine_publisher    | sine_node       | Python | 10 Hz 发布 0.5 Hz 正弦到 /sine                  |
| sine_publisher    | sine_subscriber | Python | 订阅 /sine，日志打印                              |
| cpp_sine_listener | sine_listener   | C++    | 订阅 /sine，日志打印（跨语言验证）                       |
| tracking_sim      | circle_driver   | Python | 10 Hz 发布 /cmd_vel（固定 v、ω）                  |
| tracking_sim      | odom_recorder   | Python | 订阅 /odom，写 data/odom_log.csv               |
| tracking_sim      | tracking_error  | Python | 订阅 /odom → 计算 e_y, e_psi → 发布 /tracking_error |
| tracking_sim      | error_recorder  | Python | 订阅 /tracking_error，写 data/error_log.csv     |

### 话题与 bridge

| 话题                | 类型                              | 方向           | bridge 参数 / 说明                                                      |
| ----------------- | ------------------------------- | ------------ | ------------------------------------------------------------------ |
| /clock            | rosgraph_msgs/msg/Clock         | Gazebo → ROS | `/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock`                      |
| /cmd_vel          | geometry_msgs/msg/Twist         | ROS → Gazebo | `/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist`                    |
| /odom             | nav_msgs/msg/Odometry           | Gazebo → ROS | `/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry`                      |
| /tracking_error   | std_msgs/msg/Float64MultiArray  | ROS 内部       | data = [e_y (m), e_psi (rad)]，不经 Gazebo                             |
| /sine             | std_msgs/msg/Float64            | ROS 内部       | W1 示例，不经过 Gazebo                                                    |

### 误差与参考轨迹定义（W3）

参考圆：圆心 (cx, cy) = (0, 0.5)，半径 R = 0.5 m，逆时针（CCW）。
给定机器人位姿 (x, y, θ)（θ 为 yaw）：

| 量 | 定义 |
|---|---|
| φ | `atan2(y − cy, x − cx)`（圆心指向机器人的方向角） |
| e_y | `hypot(x − cx, y − cy) − R`，圆外为正、圆内为负（m） |
| θ_ref | `φ + π/2`（CCW 切向航向；顺时针为 `φ − π/2`） |
| e_psi | `wrap_to_pi(θ_ref − θ)`，归一到 [−π, π)（rad） |

实现位于 `src/tracking_sim/tracking_sim/errors.py`（纯函数，不依赖 ROS）。

## 系统结构（W2–W3）

```
                    ros_gz_bridge（parameter_bridge）
                    /clock  [ ]      /cmd_vel  ]      /odom  [
ROS2 侧                                                      Gazebo 侧
circle_driver ──/cmd_vel──▶ bridge ──/cmd_vel──▶ gz-sim 差速车（DiffDrive 插件）
                                                   │
odom_recorder ◀──/odom──── bridge ◀──/odom─────────┘
     │
     ▼
data/odom_log.csv ──▶ scripts/plot_odom.py ──▶ docs/images/w2_circle_trajectory.png

/odom ──▶ tracking_error（circle_errors：e_y, e_psi）──▶ /tracking_error
                                                             │
                                                             ▼
data/error_log.csv ◀── error_recorder ◀─────────────────────┘
     │
     ▼
scripts/plot_error.py ──▶ docs/images/w3_tracking_error.png
```

## 实验结果

### W2：固定圆轨迹（开环）

![w2 circle trajectory](docs/images/w2_circle_trajectory.png)

| 指标             | 值                            |
| -------------- | ---------------------------- |
| 速度指令           | v = 0.2 m/s，ω = 0.4 rad/s    |
| 理论半径 / 周期      | 0.5 m / 5π ≈ 15.71 s         |
| 实测半径（均值 ± std） | 0.499 ± 0.013 m              |
| 实测周期           | 15.708 s（7.628 圈 / 119.82 s） |

注：以上结果来自 `/odom`（轮速积分得到的里程计），尚未与 Gazebo 世界真值对照（计划补充）。

### W3：跟踪误差（开环，参考圆与开环圆重合）

![w3 tracking error](docs/images/w3_tracking_error.png)

| 指标 | 值（1718 个样本，约 37 s） |
| --- | --- |
| RMSE e_y | 6.53 × 10⁻¹¹ m |
| RMSE e_psi | 1.14 × 10⁻¹⁰ rad |

说明：当前小车按固定 v、ω 开环行驶，其 `/odom` 轨迹与参考圆解析重合，因此误差处于浮点噪声量级是**预期结果**；这张图是 W4 PID 控制器接入后对比的基线。误差计算同样基于 `/odom`，尚未与 Gazebo 世界真值对照。

## 目录结构

```
ros2-trajectory-tracking/
├── README.md
├── .gitignore
├── .gitattributes
├── .vscode/
├── config/                  # 预留：参数配置（W4 起使用）
├── data/                    # 运行时数据（*.csv 被 .gitignore 忽略）
├── docs/
│   ├── HANDOVER.md          # 交接文档 / 交接提示词
│   ├── env-log.md           # 环境基线（含采集命令与已知问题）
│   ├── images/              # 截图与结果图
│   └── reports/             # 日报、周报（W1–W3）
├── launch/
│   └── sim.launch.py        # 一条命令启动 Gazebo + 小车 + bridge
├── models/
│   └── diff_bot.urdf        # 差速小车 URDF（含 DiffDrive 插件配置）
├── scripts/
│   ├── plot_odom.py         # /odom → 轨迹图与统计
│   └── plot_error.py        # 误差 → RMSE 与误差曲线
└── src/
    ├── sine_publisher/      # W1：Python 发布/订阅示例
    ├── cpp_sine_listener/   # W1：C++ 订阅示例（ament_cmake）
    └── tracking_sim/        # W2–W3：circle_driver、odom_recorder、errors、
                             #        tracking_error_node、error_recorder
```

> `build/`、`install/`、`log/` 由 `colcon build` 生成，不在版本库中。

## 已知问题

| 问题                         | 现象                                                      | 处理                                                  |
| -------------------------- | ------------------------------------------------------- | --------------------------------------------------- |
| ROS apt 签名密钥过期（2025-06-01） | `EXPKEYSIG F42ED6FBAB17C654` / repository is not signed | 从 raw.githubusercontent 重取 ros.key（已续期至 2030-06-01） |
| 境外 CDN 不可达                 | `curl: (35)` / `(56)`，速度为 0                             | 开 VPN；apt 源改清华镜像                                    |
| create 用相对路径找不到模型文件        | `Error finding file [models/...]`                       | Gazebo 服务器按自己的工作目录解析路径；改用绝对路径                       |
| 停发 /cmd_vel 后小车继续行驶        | 发布者停止后车不停                                               | DiffDrive 插件无指令超时，需 watchdog / 主动发零速（计划 W6）         |
| Windows 下 CRLF 警告          | `CRLF will be replaced by LF`                           | 用 `.gitattributes`（`* text=auto eol=lf`）统一仓库为 LF    |
| Gazebo 启动后默认暂停             | 底部显示 `0.00%`，`/odom` 不更新                                  | 点 ▶ 运行；`ros2 topic hz /odom` 可确认数据是否在流               |
| 同名节点重复运行                  | `ros2 node list` 出现两个 `/circle_driver` 并警告               | 关闭多余终端；先 `ros2 node list` 确认再启动                       |

更多环境记录见 [docs/env-log.md](docs/env-log.md)。

## 路线图

- W1 完成：ROS2 Jazzy 环境；Python 发布/订阅与 C++ 订阅（跨语言验证）
- W2 完成：Gazebo Harmonic 差速小车（URDF + DiffDrive 插件）；单命令 launch；/odom 圆轨迹记录、统计与绘图
- W3 完成：参考圆与误差定义；感知节点 `/tracking_error`；误差记录与误差曲线
- W4 进行中：PID 控制器接入（前馈 + P，后续加 I/D 与调参），跟踪误差量化与可视化，控制周期计时，参数配置
- W5 计划：MPC 控制器与 PID 对比实验
- W6 计划：故障注入（量测噪声、通信延迟、丢包），watchdog
- W7 计划：两车编队与通信时延补偿
- W8 计划：单元测试、CI、录屏与文档整理
