from models import Course


# 自定义业务异常，用于统一处理选课失败的情况
class EnrollmentException(Exception):
    pass


class EnrollmentService:
    """选课业务逻辑服务类"""

    def select_course(self, student_id: str, course: Course) -> bool:
        """
        学生选课操作的核心逻辑
        :param student_id: 学号
        :param course: 课程对象
        :return: 选课是否成功 (bool)
        :raises EnrollmentException: 校验失败时抛出业务异常
        """

        # 1. 校验：是否处于选课开放时段
        if not self._check_system_time_open():
            raise EnrollmentException("当前非选课时间，选课失败！")

        # 2. 校验：课程是否已满
        if course.current_count >= course.max_capacity:
            raise EnrollmentException("该课程人数已满，选课失败！")

        # 3. 校验：时间冲突（模拟检测，实际需查询学生已选课表比对）
        if self._check_time_conflict(student_id, course.class_time):
            raise EnrollmentException("与已选课程时间冲突，选课失败！")

        # 4. 校验：学分是否超限
        if self._check_credit_limit(student_id, course.credit):
            raise EnrollmentException("超过个人学分上限，选课失败！")

        # 5. 校验通过：执行写入数据库等持久化操作（此处模拟）
        try:
            self._save_enrollment_record(student_id, course.course_id)
            self._update_course_count(course.course_id)
            return True
        except Exception as e:
            # 实际开发中这里会捕获数据库异常并回滚事务
            raise EnrollmentException(f"系统异常，选课失败: {str(e)}")

    # --- 以下是私有辅助方法，模拟与其他模块（如 DAO、配置模块）的接口调用 ---

    def _check_system_time_open(self) -> bool:
        """调用系统配置模块，校验是否在开放时间"""
        return True  # 假设当前允许选课

    def _check_time_conflict(self, student_id: str, class_time: str) -> bool:
        """调用数据库查询，校验时间是否冲突"""
        return False  # 假设无冲突

    def _check_credit_limit(self, student_id: str, add_credit: float) -> bool:
        """调用学生模块，获取已选总学分，判断加上新学分是否超过限制"""
        MAX_CREDITS_LIMIT = 25.0
        # 模拟查询学生当前已选学分
        current_credits = 20.0
        return (current_credits + add_credit) > MAX_CREDITS_LIMIT

    def _save_enrollment_record(self, student_id: str, course_id: str):
        """调用 DAO 层：插入选课记录"""
        # 伪代码: INSERT INTO enrollment ...
        pass

    def _update_course_count(self, course_id: str):
        """调用 DAO 层：更新课程已选人数 +1"""
        # 伪代码: UPDATE course SET count = count + 1 ...
        pass