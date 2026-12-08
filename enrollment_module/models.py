from dataclasses import dataclass

@dataclass
class Course:
    """课程数据传输对象"""
    course_id: str       # 课程号
    course_name: str     # 课程名
    credit: float        # 学分
    class_time: str      # 上课时间（如：周一-1-2）
    max_capacity: int    # 最大容量
    current_count: int   # 当前已选人数