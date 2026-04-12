# student.py
class Student:
    # """학생 정보를 관리하는 클래스"""
    
    # 클래스 변수 (모든 인스턴스가 공유)
    school_name = "Python Academy"
    total_students = 0
    
    def __init__(self, name, age, student_id):
        # """생성자: 학생 객체 초기화"""
        self.name = name          # 인스턴스 변수
        self.age = age
        self.student_id = student_id
        self.grades = []          # 빈 리스트로 초기화
        Student.total_students += 1
    
    def add_grade(self, subject, score):
        # """성적 추가"""
        self.grades.append({
            'subject': subject,
            'score': score
        })
    
    def get_average(self):
        # """평균 성적 계산"""
        if not self.grades:
            return 0
        total = sum(grade['score'] for grade in self.grades)
        return total / len(self.grades)
    
    def introduce(self):
        # """학생 소개"""
        return f"안녕하세요, {self.name}입니다. {self.age}살이고 학번은 {self.student_id}입니다."
    
    def show_report(self):
        # """성적표 출력"""
        print(f"\n=== {self.name} 성적표 ===")
        print(f"학교: {Student.school_name}")
        print(f"학번: {self.student_id}")
        print("\n과목별 성적:")
        for grade in self.grades:
            print(f"  - {grade['subject']}: {grade['score']}점")
        print(f"\n평균: {self.get_average():.2f}점")
    
    @classmethod
    def get_total_students(cls):
        # """전체 학생 수 반환 (클래스 메서드)"""
        return cls.total_students
    
    def __str__(self):
        # """객체를 문자열로 표현"""
        return f"Student({self.name}, {self.age}세, ID: {self.student_id})"


# 테스트 코드
if __name__ == "__main__":
    # 학생 객체 생성
    student1 = Student("김철수", 20, "2024001")
    student2 = Student("이영희", 21, "2024002")
    student3 = Student("박민수", 19, "2024003")
    
    # 성적 추가
    student1.add_grade("Python", 95)
    student1.add_grade("Math", 88)
    student1.add_grade("English", 92)
    
    student2.add_grade("Python", 100)
    student2.add_grade("Math", 95)
    
    student3.add_grade("Python", 85)
    student3.add_grade("Math", 90)
    student3.add_grade("English", 88)
    student3.add_grade("Physics", 92)
    
    # 소개
    print(student1.introduce())
    print(student2.introduce())
    print()
    
    # 성적표 출력
    student1.show_report()
    student2.show_report()
    student3.show_report()
    
    # 전체 학생 수
    print(f"\n총 학생 수: {Student.get_total_students()}명")
    
    # __str__ 메서드 테스트
    print(f"\n{student1}")
    print(f"{student2}")
    print(f"{student3}")