# advanced_video.py
import cv2
import numpy as np


class BackgroundSubtraction:
    """배경 제거"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        
        # 배경 제거기 (MOG2)
        self.bg_subtractor = cv2.createBackgroundSubtractorMOG2(
            history=500,
            varThreshold=16,
            detectShadows=True
        )
    
    def run(self):
        """실행"""
        print("배경 제거 (q: 종료)")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # 배경 제거
            fg_mask = self.bg_subtractor.apply(frame)
            
            # 노이즈 제거
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
            fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
            
            # 전경 추출
            foreground = cv2.bitwise_and(frame, frame, mask=fg_mask)
            
            # 표시
            cv2.imshow('Original', frame)
            cv2.imshow('Foreground Mask', fg_mask)
            cv2.imshow('Foreground', foreground)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()


class OpticalFlow:
    """광학 흐름"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        
        # 파라미터
        self.lk_params = dict(
            winSize=(15, 15),
            maxLevel=2,
            criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03)
        )
        
        self.prev_gray = None
        self.prev_points = None
    
    def run(self):
        """실행"""
        print("광학 흐름 (Lucas-Kanade)")
        print("r: 리셋, q: 종료")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            if self.prev_gray is None:
                self.prev_gray = gray
                # 코너 검출
                self.prev_points = cv2.goodFeaturesToTrack(
                    gray, maxCorners=100, qualityLevel=0.3,
                    minDistance=7, blockSize=7
                )
                continue
            
            if self.prev_points is not None and len(self.prev_points) > 0:
                # 광학 흐름 계산
                next_points, status, error = cv2.calcOpticalFlowPyrLK(
                    self.prev_gray, gray, self.prev_points, None,
                    **self.lk_params
                )
                
                if next_points is not None:
                    # 성공한 점만
                    good_prev = self.prev_points[status == 1]
                    good_next = next_points[status == 1]
                    
                    # 그리기
                    for i, (prev, next) in enumerate(zip(good_prev, good_next)):
                        x1, y1 = prev.ravel()
                        x2, y2 = next.ravel()
                        
                        # 선
                        cv2.line(frame, (int(x1), int(y1)), (int(x2), int(y2)),
                                (0, 255, 0), 2)
                        
                        # 점
                        cv2.circle(frame, (int(x2), int(y2)), 5, (0, 0, 255), -1)
                    
                    # 업데이트
                    self.prev_points = good_next.reshape(-1, 1, 2)
            
            cv2.imshow('Optical Flow', frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            # r: 리셋
            if key == ord('r'):
                self.prev_points = cv2.goodFeaturesToTrack(
                    gray, maxCorners=100, qualityLevel=0.3,
                    minDistance=7, blockSize=7
                )
            
            # q: 종료
            elif key == ord('q'):
                break
            
            self.prev_gray = gray
        
        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=== 고급 비디오 기능 ===\n")
    
    print("1. 배경 제거")
    print("2. 광학 흐름")
    
    choice = input("\n선택 (1-2): ")
    
    if choice == '1':
        app = BackgroundSubtraction()
        app.run()
    elif choice == '2':
        app = OpticalFlow()
        app.run()
    else:
        print("잘못된 선택")