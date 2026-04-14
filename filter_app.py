# filter_app.py
import cv2
import numpy as np
import os
import sys

class FilterApp:
    """이미지 필터 애플리케이션"""
    
    def __init__(self):
        self.original = None
        self.current = None
        self.history = []
        self.filename = None
    
    def load(self, filepath):
        """이미지 로드"""
        if not os.path.exists(filepath):
            print(f"오류: 파일을 찾을 수 없습니다 - {filepath}")
            return False
        
        self.original = cv2.imread(filepath)
        if self.original is None:
            print(f"오류: 이미지를 불러올 수 없습니다 - {filepath}")
            return False
        
        self.current = self.original.copy()
        self.history = [('original', self.original.copy())]
        self.filename = os.path.basename(filepath)
        
        print(f"\n✓ 이미지 로드 성공: {self.filename}")
        h, w = self.current.shape[:2]
        print(f"크기: {w} x {h}")
        return True
    
    # === 블러 필터 ===
    def apply_gaussian_blur(self, kernel_size=5):
        """가우시안 블러"""
        if kernel_size % 2 == 0:
            kernel_size += 1
        self.current = cv2.GaussianBlur(self.current, (kernel_size, kernel_size), 0)
        self.history.append(('gaussian_blur', self.current.copy()))
        print(f"✓ Gaussian Blur 적용: kernel={kernel_size}")
    
    def apply_median_blur(self, kernel_size=5):
        """중간값 블러"""
        if kernel_size % 2 == 0:
            kernel_size += 1
        self.current = cv2.medianBlur(self.current, kernel_size)
        self.history.append(('median_blur', self.current.copy()))
        print(f"✓ Median Blur 적용: kernel={kernel_size}")
    
    def apply_bilateral_filter(self, d=9, sigma_color=75, sigma_space=75):
        """양방향 필터"""
        self.current = cv2.bilateralFilter(self.current, d, sigma_color, sigma_space)
        self.history.append(('bilateral', self.current.copy()))
        print(f"✓ Bilateral Filter 적용")
    
    # === 샤프닝 ===
    def apply_sharpen(self, strength=1.0):
        """샤프닝"""
        kernel = np.array([
            [0, -1, 0],
            [-1, 5 + strength, -1],
            [0, -1, 0]
        ])
        self.current = cv2.filter2D(self.current, -1, kernel)
        self.history.append(('sharpen', self.current.copy()))
        print(f"✓ Sharpen 적용: strength={strength}")
    
    # === 엣지 검출 ===
    def apply_canny(self, t1=50, t2=150):
        """Canny 엣지"""
        gray = cv2.cvtColor(self.current, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, t1, t2)
        self.current = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        self.history.append(('canny', self.current.copy()))
        print(f"✓ Canny Edge 적용: {t1}, {t2}")
    
    # === 색상 변환 ===
    def apply_grayscale(self):
        """흑백 변환"""
        gray = cv2.cvtColor(self.current, cv2.COLOR_BGR2GRAY)
        self.current = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        self.history.append(('grayscale', self.current.copy()))
        print("✓ Grayscale 변환")
    
    def apply_hsv_adjust(self, h_shift=0, s_scale=1.0, v_scale=1.0):
        """HSV 조정"""
        hsv = cv2.cvtColor(self.current, cv2.COLOR_BGR2HSV).astype(np.float32)
        
        # Hue 시프트
        hsv[:, :, 0] = (hsv[:, :, 0] + h_shift) % 180
        
        # Saturation 스케일
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * s_scale, 0, 255)
        
        # Value 스케일
        hsv[:, :, 2] = np.clip(hsv[:, :, 2] * v_scale, 0, 255)
        
        hsv = hsv.astype(np.uint8)
        self.current = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        self.history.append(('hsv_adjust', self.current.copy()))
        print(f"✓ HSV 조정: h={h_shift}, s={s_scale}, v={v_scale}")
    
    # === 히스토그램 ===
    def apply_equalize(self):
        """히스토그램 평활화"""
        ycrcb = cv2.cvtColor(self.current, cv2.COLOR_BGR2YCrCb)
        ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
        self.current = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
        self.history.append(('equalize', self.current.copy()))
        print("✓ Histogram Equalization 적용")
    
    def apply_clahe(self, clip_limit=2.0):
        """CLAHE"""
        ycrcb = cv2.cvtColor(self.current, cv2.COLOR_BGR2YCrCb)
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
        ycrcb[:, :, 0] = clahe.apply(ycrcb[:, :, 0])
        self.current = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
        self.history.append(('clahe', self.current.copy()))
        print(f"✓ CLAHE 적용: clip={clip_limit}")
    
    # === 유틸리티 ===
    def reset(self):
        """원본으로 리셋"""
        if self.original is not None:
            self.current = self.original.copy()
            self.history = [('original', self.original.copy())]
            print("✓ 원본으로 복구")
    
    def undo(self):
        """되돌리기"""
        if len(self.history) > 1:
            self.history.pop()
            self.current = self.history[-1][1].copy()
            print(f"✓ 되돌리기: {self.history[-1][0]}")
        else:
            print("더 이상 되돌릴 수 없습니다.")
    
    def save(self, output_path=None):
        """저장"""
        if self.current is None:
            print("저장할 이미지가 없습니다.")
            return False
        
        if output_path is None:
            name, ext = os.path.splitext(self.filename)
            output_path = f"{name}_filtered{ext}"
        
        cv2.imwrite(output_path, self.current)
        print(f"✓ 저장 완료: {output_path}")
        return True
    
    def show_history(self):
        """필터 히스토리 표시"""
        print("\n=== 적용된 필터 ===")
        for i, (name, _) in enumerate(self.history):
            marker = "→" if i == len(self.history) - 1 else " "
            print(f"{marker} {i}. {name}")
    
    def compare(self):
        """원본과 비교"""
        if self.original is None:
            return None
        
        h, w = self.original.shape[:2]
        comparison = np.zeros((h, w*2, 3), dtype=np.uint8)
        
        comparison[:, :w] = self.original
        comparison[:, w:] = self.current
        
        # 라벨
        cv2.putText(comparison, "ORIGINAL", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(comparison, "FILTERED", (w+10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        return comparison
    
    def show_menu(self):
        """메뉴 표시"""
        print("\n" + "="*60)
        print("이미지 필터 앱 - 명령어")
        print("="*60)
        print("=== 블러 ===")
        print("blur gaussian K     - Gaussian Blur (K=kernel size)")
        print("blur median K       - Median Blur")
        print("blur bilateral      - Bilateral Filter")
        print("\n=== 샤프닝 ===")
        print("sharpen [S]         - Sharpen (S=strength, default 1.0)")
        print("\n=== 엣지 ===")
        print("edge canny [T1 T2]  - Canny Edge (default 50 150)")
        print("\n=== 색상 ===")
        print("gray                - Grayscale")
        print("hsv H S V           - HSV Adjust (H=hue shift, S/V=scale)")
        print("\n=== 히스토그램 ===")
        print("equalize            - Histogram Equalization")
        print("clahe [C]           - CLAHE (C=clip limit, default 2.0)")
        print("\n=== 유틸 ===")
        print("reset               - 원본 복구")
        print("undo                - 되돌리기")
        print("history             - 필터 히스토리")
        print("compare             - 원본과 비교")
        print("save [PATH]         - 저장")
        print("menu                - 메뉴 표시")
        print("quit                - 종료")
        print("="*60)
    
    def run(self, filepath):
        """대화형 실행"""
        if not self.load(filepath):
            return
        
        self.show_menu()
        
        while True:
            try:
                command = input("\n필터> ").strip().split()
                
                if not command:
                    continue
                
                cmd = command[0].lower()
                
                if cmd in ['quit', 'exit', 'q']:
                    print("종료합니다.")
                    break
                
                elif cmd == 'menu':
                    self.show_menu()
                
                elif cmd == 'blur' and len(command) >= 2:
                    blur_type = command[1].lower()
                    if blur_type == 'gaussian' and len(command) >= 3:
                        self.apply_gaussian_blur(int(command[2]))
                    elif blur_type == 'median' and len(command) >= 3:
                        self.apply_median_blur(int(command[2]))
                    elif blur_type == 'bilateral':
                        self.apply_bilateral_filter()
                    else:
                        print("사용법: blur gaussian K | blur median K | blur bilateral")
                
                elif cmd == 'sharpen':
                    strength = float(command[1]) if len(command) > 1 else 1.0
                    self.apply_sharpen(strength)
                
                elif cmd == 'edge' and len(command) >= 2:
                    if command[1].lower() == 'canny':
                        t1 = int(command[2]) if len(command) > 2 else 50
                        t2 = int(command[3]) if len(command) > 3 else 150
                        self.apply_canny(t1, t2)
                
                elif cmd == 'gray':
                    self.apply_grayscale()
                
                elif cmd == 'hsv' and len(command) >= 4:
                    h = int(command[1])
                    s = float(command[2])
                    v = float(command[3])
                    self.apply_hsv_adjust(h, s, v)
                
                elif cmd == 'equalize':
                    self.apply_equalize()
                
                elif cmd == 'clahe':
                    clip = float(command[1]) if len(command) > 1 else 2.0
                    self.apply_clahe(clip)
                
                elif cmd == 'reset':
                    self.reset()
                
                elif cmd == 'undo':
                    self.undo()
                
                elif cmd == 'history':
                    self.show_history()
                
                elif cmd == 'compare':
                    comparison = self.compare()
                    if comparison is not None:
                        cv2.imwrite('comparison.jpg', comparison)
                        print("✓ 비교 이미지 저장: comparison.jpg")
                
                elif cmd == 'save':
                    path = command[1] if len(command) > 1 else None
                    self.save(path)
                
                else:
                    print("알 수 없는 명령어입니다. 'menu'를 입력하세요.")
            
            except KeyboardInterrupt:
                print("\n종료합니다.")
                break
            except Exception as e:
                print(f"오류: {str(e)}")


# 테스트 코드
if __name__ == "__main__":
    print("=== 이미지 필터 앱 ===\n")
    
    # 샘플 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 명령행 인자
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = 'sample_colorbar.jpg'
        print(f"기본 파일 사용: {filepath}")
        print("사용법: python filter_app.py [이미지파일]\n")
    
    # 앱 실행
    app = FilterApp()
    app.run(filepath)