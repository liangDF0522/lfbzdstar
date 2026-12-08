from models import Course
from services import EnrollmentService, EnrollmentException


def main():
    """模拟系统接口层（Controller）接收前端请求"""
    # 实例化服务类
    service = EnrollmentService()

    # 模拟前端传入的数据：假设当前课程学分3.0，已选20学分，上限25（触发学分超限异常）
    target_course = Course(
        course_id="C001",
        course_name="软件工程",
        credit=3.0,
        class_time="周一-1-2",
        max_capacity=50,
        current_count=48
    )
    current_student_id = "2024102058"

    print(f"学生 [{current_student_id}] 尝试选修课程 [{target_course.course_name}]...")

    try:
        # 调用模块接口
        success = service.select_course(current_student_id, target_course)
        if success:
            print("Result: 选课成功！")
    except EnrollmentException as e:
        # 捕获业务异常，返回给前端清晰的错误提示
        print(f"Result: 选课失败 - {e}")


if __name__ == "__main__":
    main()