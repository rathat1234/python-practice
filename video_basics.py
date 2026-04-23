# video_basics.py
import cv2
import time
import numpy as np


class VideoBasics:
    """비디오 처리 기초"""
    
    @staticmethod
    def webcam_display():
        """웹캠 표시"""
        print("웹캠을 엽니다... (q: 종료)")
        
        # 웹캠 열기 (0: 기본 웹캠)
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("웹캠을 열 수 없습니다")
            return
        
        while True:
            # 프레임 읽기
            ret, frame = cap.read()
            
            if not ret:
                print("프레임을 읽을 수 없습니다")
                break
            
            # 표시
            cv2.imshow('Webcam', frame)
            
            # 'q' 키로 종료
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # 해제
        cap.release()
        cv2.destroyAllWindows()
        print("종료됨")
    
    @staticmethod
    def webcam_properties():
        """웹캠 속성 확인"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("웹캠을 열 수 없습니다")
            return
        
        # 속성 확인
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        
        print(f"해상도: {width}x{height}")
        print(f"FPS: {fps}")
        
        # 속성 변경
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        new_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        new_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        print(f"변경 후: {new_width}x{new_height}")
        
        cap.release()
    
    @staticmethod
    def fps_counter():
        """FPS 측정 및 표시"""
        print("FPS 카운터 (q: 종료)")
        
        cap = cv2.VideoCapture(0)
        
        # FPS 계산용
        prev_time = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # FPS 계산
            current_time = time.time()
            fps = 1 / (current_time - prev_time) if prev_time > 0 else 0
            prev_time = current_time
            
            # FPS 표시
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow('FPS Counter', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    @staticmethod
    def video_file_playback(video_path):
        """비디오 파일 재생"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"비디오 파일을 열 수 없습니다: {video_path}")
            return
        
        # 파일 속성
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = frame_count / fps if fps > 0 else 0
        
        print(f"FPS: {fps}, 프레임 수: {frame_count}, 길이: {duration:.1f}초")
        
        # 재생
        while True:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            cv2.imshow('Video Playback', frame)
            
            # FPS에 맞춰 대기
            if cv2.waitKey(int(1000/fps)) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    @staticmethod
    def video_recording():
        """비디오 녹화"""
        print("비디오 녹화 시작 (q: 종료)")
        
        cap = cv2.VideoCapture(0)
        
        # 코덱 설정
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        
        # 출력 설정
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = 20.0
        
        out = cv2.VideoWriter('output.avi', fourcc, fps, (width, height))
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            # 녹화
            out.write(frame)
            frame_count += 1
            
            # 녹화 중 표시
            cv2.putText(frame, f"REC {frame_count}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            
            cv2.imshow('Recording', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        out.release()
        cv2.destroyAllWindows()
        
        print(f"녹화 완료: output.avi ({frame_count} 프레임)")
    
    @staticmethod
    def keyboard_controls():
        """키보드 제어"""
        print("키보드 제어:")
        print("  스페이스: 일시정지")
        print("  s: 스크린샷")
        print("  q: 종료")
        
        cap = cv2.VideoCapture(0)
        paused = False
        screenshot_count = 0
        
        while True:
            if not paused:
                ret, frame = cap.read()
                if not ret:
                    break
            
            # 상태 표시
            status = "PAUSED" if paused else "LIVE"
            cv2.putText(frame, status, (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow('Keyboard Controls', frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            # 스페이스: 일시정지
            if key == ord(' '):
                paused = not paused
            
            # s: 스크린샷
            elif key == ord('s'):
                screenshot_count += 1
                filename = f'screenshot_{screenshot_count}.jpg'
                cv2.imwrite(filename, frame)
                print(f"스크린샷 저장: {filename}")
            
            # q: 종료
            elif key == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=== VideoCapture 기초 ===\n")
    
    # 메뉴
    print("1. 웹캠 표시")
    print("2. 웹캠 속성")
    print("3. FPS 카운터")
    print("4. 비디오 녹화")
    print("5. 키보드 제어")
    
    choice = input("\n선택 (1-5): ")
    
    if choice == '1':
        VideoBasics.webcam_display()
    elif choice == '2':
        VideoBasics.webcam_properties()
    elif choice == '3':
        VideoBasics.fps_counter()
    elif choice == '4':
        VideoBasics.video_recording()
    elif choice == '5':
        VideoBasics.keyboard_controls()
    else:
        print("잘못된 선택")