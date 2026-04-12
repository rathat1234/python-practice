# file_organizer.py
import os
import shutil
from datetime import datetime
import json


class FileOrganizer:
    """파일 자동 정리 프로그램"""
    
    def __init__(self, target_dir):
        self.target_dir = target_dir
        self.history_file = "organize_history.json"
        self.history = []
        
        # 확장자별 카테고리
        self.categories = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
            'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.md'],
            'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv'],
            'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Code': ['.py', '.java', '.cpp', '.c', '.js', '.html', '.css', '.php'],
            'Others': []  # 기타
        }
    
    def scan_files(self):
        """파일 스캔"""
        try:
            files = [f for f in os.listdir(self.target_dir) 
                    if os.path.isfile(os.path.join(self.target_dir, f))]
            print(f"\n총 {len(files)}개의 파일을 찾았습니다.")
            return files
        except Exception as e:
            print(f"파일 스캔 실패: {str(e)}")
            return []
    
    def get_category(self, filename):
        """파일의 카테고리 결정"""
        ext = os.path.splitext(filename)[1].lower()
        
        for category, extensions in self.categories.items():
            if ext in extensions:
                return category
        return 'Others'
    
    def organize(self, dry_run=False):
        """파일 정리 실행"""
        files = self.scan_files()
        if not files:
            print("정리할 파일이 없습니다.")
            return
        
        # 파일 분류
        organized = {}
        for file in files:
            category = self.get_category(file)
            if category not in organized:
                organized[category] = []
            organized[category].append(file)
        
        # 결과 출력
        print("\n=== 분류 결과 ===")
        for category, files_list in organized.items():
            print(f"{category}: {len(files_list)}개")
            for f in files_list[:3]:  # 처음 3개만 표시
                print(f"  - {f}")
            if len(files_list) > 3:
                print(f"  ... 외 {len(files_list) - 3}개")
        
        if dry_run:
            print("\n[미리보기 모드] 실제로 파일을 이동하지 않았습니다.")
            return
        
        # 실제 이동
        print("\n파일 이동 중...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        session_history = {
            'timestamp': timestamp,
            'moves': []
        }
        
        for category, files_list in organized.items():
            # 카테고리 폴더 생성
            category_dir = os.path.join(self.target_dir, category)
            if not os.path.exists(category_dir):
                os.makedirs(category_dir)
            
            # 파일 이동
            for file in files_list:
                src = os.path.join(self.target_dir, file)
                dst = os.path.join(category_dir, file)
                
                try:
                    shutil.move(src, dst)
                    session_history['moves'].append({
                        'file': file,
                        'from': self.target_dir,
                        'to': category_dir
                    })
                    print(f"  ✓ {file} → {category}/")
                except Exception as e:
                    print(f"  ✗ {file} 이동 실패: {str(e)}")
        
        # 히스토리 저장
        self.save_history(session_history)
        print(f"\n정리 완료! (이동: {len(session_history['moves'])}개)")
    
    def save_history(self, session):
        """작업 히스토리 저장"""
        try:
            # 기존 히스토리 로드
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    history = json.load(f)
            else:
                history = []
            
            # 새 세션 추가
            history.append(session)
            
            # 저장
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
            
            print(f"히스토리 저장 완료: {self.history_file}")
        except Exception as e:
            print(f"히스토리 저장 실패: {str(e)}")
    
    def undo_last(self):
        """마지막 작업 취소"""
        try:
            if not os.path.exists(self.history_file):
                print("취소할 작업이 없습니다.")
                return
            
            with open(self.history_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
            
            if not history:
                print("취소할 작업이 없습니다.")
                return
            
            # 마지막 세션 가져오기
            last_session = history.pop()
            
            print(f"\n{last_session['timestamp']} 작업을 취소합니다...")
            
            # 파일 되돌리기
            for move in reversed(last_session['moves']):
                src = os.path.join(move['to'], move['file'])
                dst = os.path.join(move['from'], move['file'])
                
                try:
                    shutil.move(src, dst)
                    print(f"  ✓ {move['file']} 복원됨")
                except Exception as e:
                    print(f"  ✗ {move['file']} 복원 실패: {str(e)}")
            
            # 히스토리 업데이트
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
            
            print("\n작업 취소 완료!")
        except Exception as e:
            print(f"취소 실패: {str(e)}")
    
    def show_history(self):
        """작업 히스토리 출력"""
        try:
            if not os.path.exists(self.history_file):
                print("작업 히스토리가 없습니다.")
                return
            
            with open(self.history_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
            
            if not history:
                print("작업 히스토리가 없습니다.")
                return
            
            print("\n=== 작업 히스토리 ===")
            for i, session in enumerate(history, 1):
                print(f"\n{i}. {session['timestamp']}")
                print(f"   이동한 파일: {len(session['moves'])}개")
        except Exception as e:
            print(f"히스토리 조회 실패: {str(e)}")


# 테스트 코드
if __name__ == "__main__":
    import sys
    
    print("=== 파일 자동 정리 프로그램 ===\n")
    
    # 테스트용 디렉토리 (실제 사용 시 변경)
    test_dir = "test_files"
    
    # 테스트 디렉토리 생성 및 샘플 파일 생성
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
        print(f"'{test_dir}' 테스트 디렉토리를 생성했습니다.\n")
        
        # 샘플 파일 생성
        sample_files = [
            "photo1.jpg", "photo2.png", "document.pdf",
            "report.docx", "video.mp4", "song.mp3",
            "archive.zip", "script.py", "data.csv",
            "notes.txt", "presentation.pptx"
        ]
        
        for file in sample_files:
            filepath = os.path.join(test_dir, file)
            with open(filepath, 'w') as f:
                f.write("test content")
        
        print(f"{len(sample_files)}개의 샘플 파일을 생성했습니다.\n")
    
    # FileOrganizer 생성
    organizer = FileOrganizer(test_dir)
    
    # 명령행 인자 처리
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "preview":
            organizer.organize(dry_run=True)
        elif command == "run":
            organizer.organize(dry_run=False)
        elif command == "undo":
            organizer.undo_last()
        elif command == "history":
            organizer.show_history()
        else:
            print("사용법:")
            print("  python file_organizer.py preview   - 미리보기")
            print("  python file_organizer.py run       - 실행")
            print("  python file_organizer.py undo      - 마지막 작업 취소")
            print("  python file_organizer.py history   - 작업 히스토리")
    else:
        # 기본: 미리보기
        print("미리보기 모드로 실행합니다.\n")
        organizer.organize(dry_run=True)
        print("\n실제 정리: python file_organizer.py run")