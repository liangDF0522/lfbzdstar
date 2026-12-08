# 学生选课系统 - 核心选课模块 (Student Course Selection System)

## 模块说明
本仓库为《软件工程实验》项目的核心模块：**选课业务模块 (Enrollment Module)**。
采用 Python 面向对象设计，实现了完整的选课校验规则与异常处理机制。

## 技术栈
*   **语言**：Python 3.8+
*   **标准库**：`dataclasses` (用于数据模型), `typing` (类型注解)

## 目录结构
*   `enrollment_module/models.py` - 数据模型层，定义课程 (Course) 实体结构。
*   `enrollment_module/services.py` - 业务逻辑层，包含选课的 4 项核心校验与异常抛出。
*   `enrollment_module/main.py` - 控制层/测试入口，模拟接口调用与异常捕获。
*   `.gitignore` - 版本控制忽略配置，排除虚拟环境与缓存。

## 核心业务规则 (选课校验)
学生发起选课请求时，系统需依次校验以下 4 项规则（全部通过才可保存）：
1. 是否处于选课开放时间段；
2. 课程是否达到人数上限；
3. 新选课程与已选课程是否时间冲突；
4. 总学分是否超上限（当前模拟上限 25 分）。

## 如何运行
在终端中执行：
```bash
python enrollment_module/main.py
