---
name: iptv-repo
version: 1.0.0
description: iptv 仓库：134 个文件，主语言Python 10，JSON 6，HTML 4
trigger_conditions:
  - 需要理解、修改或排障 iptv 的代码
  - 在 iptv 里定位入口、数据表、对外契约或构建方式
---

# iptv 仓库技能

> 由仓库实际内容生成的骨架（README/目录/模型定义/契约/构建脚本逐项取证）。新增判断与坑位请直接在下面对应小节补充。

## 定位

**iptv**

- 远端：`https://github.com/yumoqing/iptv.git`
- 默认分支：`main`（共 44 个提交）
- 最近提交：2026-11-03 `795a5d8` chore: 忽略 init/logs 等生成物
- 规模：134 个文件；Python 10，JSON 6，HTML 4

## 目录结构

- `wwwroot/` — 前端页面与 `.dspy` 契约（服务端渲染入口）（100 个文件）
- `client/` — 10 个文件
- `iptv/` — Python 包源码（模块本体）（5 个文件）
- `models/` — 表定义（`models/*.json`，DDL/表结构唯一源）（4 个文件）
- `json/` — CRUD/界面定义（`json/*.json`：tblname+params）（3 个文件）
- `script/` — 脚本（3 个文件）
- `conf/` — 配置（`config.json`；密码为 AES 密文）（2 个文件）
- `app/` — 应用级初始化 / 菜单与页面装配（1 个文件）
- 根文件：`.gitignore`、`README.md`、`channelcheck.py`、`initln`、`pyproject.toml`、`setup.cfg`

## CRUD 定义（`json/*.json`，3 个）

- **不合规（缺 tblname/params，需修或迁走）**：`badchannels.json`、`device.json`、`iptvchannels.json`

## 对外契约（`.dspy`，30 个）

- `wwwroot/`：8 个 — add_channels.dspy、get_default_iptv.dspy、get_device.dspy、report_failed.dspy、report_playing.dspy、test_channels.dspy、…
- `wwwroot/api/`：6 个 — channels.dspy、delete.dspy、delete_channel.dspy、get_tv_groups.dspy、index.dspy、newest_channels.dspy
- `wwwroot/iptvchannels/`：4 个 — add_iptvchannels.dspy、delete_iptvchannels.dspy、get_iptvchannels.dspy、update_iptvchannels.dspy
- `wwwroot/taging/`：4 个 — add_taging.dspy、delete_taging.dspy、get_taging.dspy、update_taging.dspy
- `wwwroot/tags/`：4 个 — add_tags.dspy、delete_tags.dspy、get_tags.dspy、update_tags.dspy
- `wwwroot/n/`：3 个 — channel_search.dspy、get_channels.dspy、index.dspy
- `wwwroot/proxy/`：1 个 — client.dspy

## 注册入口

- `iptv/init.py` → `load_iptv()`

## 构建与运行

- `pyproject.toml`：`?` v?，依赖 0 项
- Python 包 `iptv/`：`__init__.py`、`downloadchannels.py`、`init.py`、`m3u.py`、`m3u8test.py`

## 建议阅读顺序

1. `README.md`
2. `models/`
3. `iptv/init.py`
4. `wwwroot/`

