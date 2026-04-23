# realtime_scanner.py
import cv2
import numpy as np
import time
from scanner.detector import DocumentDetector
from scanner.transformer import DocumentTransformer
from scanner.enhancer import DocumentEnhancer


class RealtimeDocumentScanner:
    """실시간 문서 스캐너"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        
        # 스캐너 모듈
        self.detector = DocumentDetector()
        self.transformer = DocumentTransformer()
        self.enhancer = DocumentEnhancer()
        
        # 상태
        self.auto_capture = False
        self.stable_frames = 0
        self.required_stable_frames = 10  # 10프레임 안정화
        self.last_contour = None
        
        # 캡처된 문서
        self.captured_docs = []
    
    def is_stable(self, current_contour):
        """윤곽선 안정 여부"""
        if self.last_contour is None:
            self.last_contour = current_contour
            return False
        
        # 면적 차이
        area1 = cv2.contourArea(self.last_contour)
        area2 = cv2.contourArea(current_contour)
        
        if area1 == 0 or area2 == 0:
            return False
        
        area_diff = abs(area1 - area2) / max(area1, area2)
        
        # 안정 조건: 면적 차이 < 5%
        is_stable = area_diff < 0.05
        
        self.last_contour = current_contour
        
        return is_stable
    
    def run(self):
        """실행"""
        print("=== 실시간 문서 스캐너 ===")
        print("\n키:")
        print("  스페이스: 수동 캡처")
        print("  a: 자동 캡처 ON/OFF")
        print("  s: 저장")
        print("  c: 초기화")
        print("  q: 종료")
        print()
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            display = frame.copy()
            
            # 문서 검출
            contour, edges = self.detector.detect(frame)
            
            if contour is not None:
                # 윤곽선 표시
                cv2.drawContours(display, [contour], -1, (0, 255, 0), 3)
                
                # 꼭짓점 표시
                for point in contour:
                    x, y = point[0]
                    cv2.circle(display, (x, y), 8, (0, 0, 255), -1)
                
                # 안정화 체크
                if self.auto_capture:
                    if self.is_stable(contour):
                        self.stable_frames += 1
                    else:
                        self.stable_frames = 0
                    
                    # 안정화되면 자동 캡처
                    if self.stable_frames >= self.required_stable_frames:
                        self.capture_document(frame, contour)
                        self.stable_frames = 0
                        self.auto_capture = False  # 한 번만 캡처
                    
                    # 진행 표시
                    progress = int(self.stable_frames / self.required_stable_frames * 100)
                    cv2.putText(display, f"Stabilizing... {progress}%", (10, 70),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 165, 0), 2)
            
            # 상태 표시
            mode = "AUTO" if self.auto_capture else "MANUAL"
            cv2.putText(display, f"Mode: {mode}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.putText(display, f"Captured: {len(self.captured_docs)}", (10, 110),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.imshow('Document Scanner', display)
            
            # 키 입력
            key = cv2.waitKey(1) & 0xFF
            
            # 스페이스: 수동 캡처
            if key == ord(' '):
                if contour is not None:
                    self.capture_document(frame, contour)
            
            # a: 자동 캡처 토글
            elif key == ord('a'):
                self.auto_capture = not self.auto_capture
                print(f"자동 캡처: {'ON' if self.auto_capture else 'OFF'}")
            
            # s: 저장
            elif key == ord('s'):
                self.save_documents()
            
            # c: 초기화
            elif key == ord('c'):
                self.captured_docs.clear()
                print("초기화됨")
            
            # q: 종료
            elif key == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()
    
    def capture_document(self, frame, contour):
        """문서 캡처"""
        try:
            # 변환
            warped, _ = self.transformer.transform(frame, contour)
            
            # 향상
            enhanced = self.enhancer.enhance(warped)
            binary = self.enhancer.adaptive_threshold(enhanced)
            
            # 저장
            self.captured_docs.append(binary)
            
            print(f"✓ 문서 캡처됨 ({len(self.captured_docs)})")
            
            # 미리보기
            h, w = binary.shape[:2]
            preview = cv2.resize(binary, (w//3, h//3))
            cv2.imshow(f'Captured {len(self.captured_docs)}', preview)
            
        except Exception as e:
            print(f"캡처 실패: {e}")
    
    def save_documents(self):
        """문서 저장"""
        if not self.captured_docs:
            print("저장할 문서가 없습니다")
            return
        
        import os
        from datetime import datetime
        
        # 출력 디렉토리
        output_dir = f'scanned_{datetime.now().strftime("%Y%m%d_%H%M%S")}'
        os.makedirs(output_dir, exist_ok=True)
        
        # 저장
        for i, doc in enumerate(self.captured_docs, 1):
            filename = os.path.join(output_dir, f'page_{i:03d}.jpg')
            cv2.imwrite(filename, doc)
        
        print(f"\n✓ {len(self.captured_docs)}개 문서 저장됨: {output_dir}")


class MotionDetector:
    """모션 감지"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.prev_frame = None
    
    def run(self):
        """실행"""
        print("모션 감지 (q: 종료)")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)
            
            if self.prev_frame is None:
                self.prev_frame = gray
                continue
            
            # 차이
            diff = cv2.absdiff(self.prev_frame, gray)
            
            # 이진화
            _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
            
            # 확장
            thresh = cv2.dilate(thresh, None, iterations=2)
            
            # 윤곽선
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL,
                                          cv2.CHAIN_APPROX_SIMPLE)
            
            # 모션 영역 표시
            for contour in contours:
                if cv2.contourArea(contour) < 500:
                    continue
                
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # 표시
            cv2.imshow('Motion Detection', frame)
            cv2.imshow('Threshold', thresh)
            
            self.prev_frame = gray
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    import sys
    sys.path.insert(0, 'D:/git/document-scanner')
    
    print("=== 실시간 문서 스캔 ===\n")
    
    print("1. 실시간 문서 스캐너")
    print("2. 모션 감지")
    
    choice = input("\n선택 (1-2): ")
    
    if choice == '1':
        scanner = RealtimeDocumentScanner()
        scanner.run()
    elif choice == '2':
        detector = MotionDetector()
        detector.run()
    else:
        print("잘못된 선택")