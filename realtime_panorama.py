# realtime_panorama.py
import cv2
import numpy as np
import time


class RealtimePanoramaCapture:
    """실시간 파노라마 캡처"""
    
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.captured_frames = []
        self.stitcher = cv2.Stitcher_create(cv2.Stitcher_PANORAMA)
    
    def run(self):
        """실행"""
        print("=== 실시간 파노라마 캡처 ===")
        print("\n키:")
        print("  스페이스: 프레임 캡처")
        print("  p: 파노라마 생성")
        print("  c: 초기화")
        print("  q: 종료")
        print()
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            
            display = frame.copy()
            
            # 상태 표시
            cv2.putText(display, f"Captured: {len(self.captured_frames)}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            if len(self.captured_frames) > 0:
                cv2.putText(display, "Press 'p' to create panorama", 
                           (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, 
                           (255, 165, 0), 2)
            else:
                cv2.putText(display, "Press SPACE to capture", 
                           (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, 
                           (255, 255, 255), 2)
            
            cv2.imshow('Panorama Capture', display)
            
            key = cv2.waitKey(1) & 0xFF
            
            # 스페이스: 캡처
            if key == ord(' '):
                self.capture_frame(frame)
            
            # p: 파노라마 생성
            elif key == ord('p'):
                if len(self.captured_frames) >= 2:
                    self.create_panorama()
                else:
                    print("최소 2개 프레임 필요")
            
            # c: 초기화
            elif key == ord('c'):
                self.captured_frames.clear()
                print("초기화됨")
            
            # q: 종료
            elif key == ord('q'):
                break
        
        self.cap.release()
        cv2.destroyAllWindows()
    
    def capture_frame(self, frame):
        """프레임 캡처"""
        self.captured_frames.append(frame.copy())
        print(f"✓ 프레임 캡처됨 ({len(self.captured_frames)})")
        
        # 썸네일 표시
        h, w = frame.shape[:2]
        thumb = cv2.resize(frame, (w//4, h//4))
        cv2.imshow(f'Frame {len(self.captured_frames)}', thumb)
    
    def create_panorama(self):
        """파노라마 생성"""
        print(f"\n파노라마 생성 중... ({len(self.captured_frames)}개 프레임)")
        
        start = time.time()
        status, pano = self.stitcher.stitch(self.captured_frames)
        elapsed = time.time() - start
        
        if status == cv2.Stitcher_OK:
            print(f"✓ 파노라마 생성 완료 ({elapsed:.2f}초)")
            
            # 저장
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f'realtime_pano_{timestamp}.jpg'
            cv2.imwrite(filename, pano)
            print(f"저장: {filename}")
            
            # 표시
            h, w = pano.shape[:2]
            scale = min(1200/w, 600/h)
            resized = cv2.resize(pano, (int(w*scale), int(h*scale)))
            cv2.imshow('Panorama Result', resized)
        else:
            print(f"✗ 파노라마 생성 실패 (status={status})")


if __name__ == "__main__":
    app = RealtimePanoramaCapture()
    app.run()