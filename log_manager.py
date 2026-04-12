# log_manager.py
import os
from datetime import datetime


class LogManager:
    # """로그 파일 관리 클래스"""
    
    def __init__(self, log_dir="logs"):
        self.log_dir = log_dir
        self.create_log_directory()
    
    def create_log_directory(self):
        # """로그 디렉토리 생성"""
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
            print(f"'{self.log_dir}' 디렉토리가 생성되었습니다.")
    
    def write_log(self, message, level="INFO"):
        # """로그 작성"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        # 오늘 날짜로 로그 파일명 생성
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = os.path.join(self.log_dir, f"log_{today}.txt")
        
        try:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
            print(f"로그 기록 완료: {message}")
        except Exception as e:
            print(f"로그 기록 실패: {str(e)}")
    
    def read_log(self, date=None):
        # """로그 읽기"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        log_file = os.path.join(self.log_dir, f"log_{date}.txt")
        
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                logs = f.readlines()
            return logs
        except FileNotFoundError:
            print(f"{date} 날짜의 로그 파일이 없습니다.")
            return []
        except Exception as e:
            print(f"로그 읽기 실패: {str(e)}")
            return []
    
    def search_logs(self, keyword, date=None):
        # """키워드로 로그 검색"""
        logs = self.read_log(date)
        results = [log for log in logs if keyword in log]
        return results
    
    def show_logs(self, date=None):
        # """로그 출력"""
        logs = self.read_log(date)
        if logs:
            print(f"\n=== 로그 ({date or '오늘'}) ===")
            for log in logs:
                print(log.strip())
        else:
            print("로그가 없습니다.")
    
    def export_to_csv(self, output_file="log_export.csv", date=None):
        # """로그를 CSV로 내보내기"""
        import csv
        
        logs = self.read_log(date)
        if not logs:
            print("내보낼 로그가 없습니다.")
            return
        
        try:
            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Timestamp', 'Level', 'Message'])
                
                for log in logs:
                    # 로그 파싱: [2024-04-13 10:30:00] [INFO] 메시지
                    parts = log.strip().split('] ')
                    if len(parts) >= 3:
                        timestamp = parts[0][1:]  # [ 제거
                        level = parts[1][1:]      # [ 제거
                        message = '] '.join(parts[2:])
                        writer.writerow([timestamp, level, message])
            
            print(f"CSV 내보내기 완료: {output_file}")
        except Exception as e:
            print(f"CSV 내보내기 실패: {str(e)}")
    
    def list_log_files(self):
        # """로그 파일 목록 출력"""
        try:
            files = os.listdir(self.log_dir)
            log_files = [f for f in files if f.startswith('log_') and f.endswith('.txt')]
            
            if log_files:
                print("\n=== 로그 파일 목록 ===")
                for f in sorted(log_files):
                    file_path = os.path.join(self.log_dir, f)
                    size = os.path.getsize(file_path)
                    print(f"  - {f} ({size} bytes)")
            else:
                print("로그 파일이 없습니다.")
        except Exception as e:
            print(f"파일 목록 조회 실패: {str(e)}")


# 테스트 코드
if __name__ == "__main__":
    # LogManager 생성
    logger = LogManager()
    
    print("=== 로그 관리 시스템 테스트 ===\n")
    
    # 1. 로그 작성
    logger.write_log("프로그램이 시작되었습니다.", "INFO")
    logger.write_log("사용자가 로그인했습니다.", "INFO")
    logger.write_log("데이터 처리 중...", "DEBUG")
    logger.write_log("경고: 메모리 사용량이 높습니다.", "WARNING")
    logger.write_log("오류: 데이터베이스 연결 실패", "ERROR")
    logger.write_log("치명적 오류: 시스템 종료", "CRITICAL")
    
    # 2. 로그 읽기
    logger.show_logs()
    
    # 3. 키워드 검색
    print("\n=== '오류' 키워드 검색 ===")
    error_logs = logger.search_logs("오류")
    for log in error_logs:
        print(log.strip())
    
    # 4. CSV로 내보내기
    print()
    logger.export_to_csv("logs_export.csv")
    
    # 5. 로그 파일 목록
    logger.list_log_files()