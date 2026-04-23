# realtime_filters.py
import cv2
import numpy as np


class RealtimeFilters:
    """실시간 필터"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.filter_mode = 'none'
        
        self.filters = {
            'none': self.filter_none,
            'gray': self.filter_gray,
            'edge': self.filter_edge,
            'blur': self.filter_blur,
            'cartoon': self.filter_cartoon,
            'sketch': self.filter_sketch
        }
    
    def filter_none(self, frame):
        """필터 없음"""
        return frame
    
    def filter_gray(self, frame):
        """흑백"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    def filter_edge(self, frame):
        """엣지 검출"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    def filter_blur(self, frame):
        """블러"""
        return cv2.GaussianBlur(frame, (15, 15), 0)
    
    def filter_cartoon(self, frame):
        """카툰 효과"""
        # 1. 엣지
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray_blur = cv2.medianBlur(gray, 7)
        edges = cv2.adaptiveThreshold(gray_blur, 255,
                                     cv2.ADAPTIVE_THRESH_MEAN_C,
                                     cv2.THRESH_BINARY, 9, 9)
        
        # 2. 색상 단순화
        color = cv2.bilateralFilter(frame, 9, 300, 300)
        
        # 3. 결합
        cartoon = cv2.bitwise_and(color, color, mask=edges)
        
        return cartoon
    
    def filter_sketch(self, frame):
        """스케치 효과"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        inv = 255 - gray
        blur = cv2.GaussianBlur(inv, (21, 21), 0)
        sketch = cv2.divide(gray, 255 - blur, scale=256)
        return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
    
    def run(self):
        """실행"""
        print("실시간 필터")
        print("키:")
        print("  0: 원본")
        print("  1: 흑백")
        print("  2: 엣지")
        print("  3: 블러")
        print("  4: 카툰")
        print("  5: 스케치")
        print("  q: 종료")
        
        filter_names = ['none', 'gray', 'edge', 'blur', 'cartoon', 'sketch']
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # 필터 적용
            filtered = self.filters[self.filter_mode](frame)
            
            # 모드 표시
            cv2.putText(filtered, f"Filter: {self.filter_mode}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow('Realtime Filters', filtered)
            
            key = cv2.waitKey(1) & 0xFF
            
            # 필터 변경
            if ord('0') <= key <= ord('5'):
                idx = key - ord('0')
                self.filter_mode = filter_names[idx]
            
            # 종료
            elif key == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()


class ColorTracker:
    """색상 추적"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        
        # HSV 범위 (파란색 기본)
        self.lower = np.array([100, 100, 100])
        self.upper = np.array([130, 255, 255])
    
    def run(self):
        """실행"""
        print("색상 추적 (파란색)")
        print("q: 종료")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            # HSV 변환
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            
            # 마스크
            mask = cv2.inRange(hsv, self.lower, self.upper)
            
            # 결과
            result = cv2.bitwise_and(frame, frame, mask=mask)
            
            # 윤곽선
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                          cv2.CHAIN_APPROX_SIMPLE)
            
            # 가장 큰 윤곽선
            if contours:
                largest = max(contours, key=cv2.contourArea)
                
                if cv2.contourArea(largest) > 500:
                    # 바운딩 박스
                    x, y, w, h = cv2.boundingRect(largest)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    
                    # 중심
                    cx, cy = x + w//2, y + h//2
                    cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
            
            # 표시
            cv2.imshow('Original', frame)
            cv2.imshow('Mask', mask)
            cv2.imshow('Result', result)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=== 실시간 필터 ===\n")
    
    print("1. 실시간 필터")
    print("2. 색상 추적")
    
    choice = input("\n선택 (1-2): ")
    
    if choice == '1':
        app = RealtimeFilters()
        app.run()
    elif choice == '2':
        tracker = ColorTracker()
        tracker.run()
    else:
        print("잘못된 선택")