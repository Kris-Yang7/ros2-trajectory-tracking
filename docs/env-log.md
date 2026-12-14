# 环境基线（Environment Baseline）

最后更新：2026-12-13

## 1. 宿主机

| 项   | 值                             | 采集命令                                                             |
| --- | ----------------------------- | ---------------------------------------------------------------- |
| OS  | Windows 11 build 26100 (24H2) | `[System.Environment]::OSVersion.Version`                        |
| CPU | Intel Core i9-14900HX         | `Get-CimInstance Win32_Processor`                                |
| 内存  | 63.8 GB                       | `(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB` |
| 磁盘  | C: 140.2GB 可用 / D: 178.8GB 可用 | `Get-CimInstance Win32_LogicalDisk`                              |

## 2. WSL

| 项        | 值                             | 采集命令                             |
| -------- | ----------------------------- | -------------------------------- |
| WSL 版本   | 客户端 3.0.5，默认版本 2              | `wsl --version` / `wsl --status` |
| 默认发行版    | Ubuntu-24.04                  | `wsl -l -v`                      |
| 原有发行版    | docker-desktop（Stopped，不用于开发） | `wsl -l -v`                      |
| UNIX 用户名 | dev                           | —                                |

## 3. Ubuntu 内部

| 项       | 值                                       | 采集命令                       |
| ------- | --------------------------------------- | -------------------------- |
| 发行版     | Ubuntu 24.04.5 LTS                      | `lsb_release -a`           |
| 内核      | 6.18.58.1-microsoft-standard-WSL2       | `uname -r`                 |
| gcc     | (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0 | `gcc --version \| head -1` |
| cmake   | 3.28.3                                  | `cmake --version`          |
| python3 | 3.12.3                                  | `python3 --version`        |
| ROS2    | 未安装（计划 D3）                              | —                          |

## 4. 变更历史

| 日期         | 变更                                                        | 验证方式                                                   |
| ---------- | --------------------------------------------------------- | ------------------------------------------------------ |
| 2026-12-13 | 安装 Ubuntu 24.04.5；装 build-essential / cmake / python3-pip | `lsb_release -a`、`cmake --version`、`python3 --version` |
| 2026-12-14 | 安装 ROS2 Jazzy desktop（清华镜像，0.11.0-1noble.20261105）        | talker/listener 双终端 Hello World : N 同步                 |

## 5. 已知问题与规避

| 问题                         | 现象                                                      | 处理                                                  |
| -------------------------- | ------------------------------------------------------- | --------------------------------------------------- |
| ROS apt 签名密钥过期（2025-06-01） | `EXPKEYSIG F42ED6FBAB17C654` / repository is not signed | 从 raw.githubusercontent 重取 ros.key（已续期至 2030-06-01） |
| 境外 CDN 不可达                 | `curl: (35)` / `(56)`，速度为 0                             | 开 VPN；apt 源改清华镜像                                    |
