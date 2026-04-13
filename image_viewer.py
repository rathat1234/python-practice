# image_viewer.py
import cv2
import numpy as np
import os
import sys

class ImageViewer:
    """명령행 이미지 뷰어"""
    
    def __init__(self):
        self.current_image = None
        self.original_image = None
        self.filename = None
    
    def load(self, filepath):
        """이미지 로드"""
        if not os.path.exists(filepath):
            print(f"오류: 파일을 찾을 수 없습니다 - {filepath}")
            return False
        
        self.current_image = cv2.imread(filepath)
        if self.current_image is None:
            print(f"오류: 이미지를 불러올 수 없습니다 - {filepath}")
            return False
        
        self.original_image = self.current_image.copy()
        self.filename = os.path.basename(filepath)
        
        print(f"\n✓ 이미지 로드 성공: {self.filename}")
        self.show_info()
        return True
    
    def show_info(self):
        """이미지 정보 표시"""
        if self.current_image is None:
            print("이미지가 로드되지 않았습니다.")
            return
        
        h, w = self.current_image.shape[:2]
        channels = self.current_image.shape[2] if len(self.current_image.shape) == 3 else 1
        
        print(f"\n--- 이미지 정보 ---")
        print(f"파일명: {self.filename}")
        print(f"크기: {w} x {h}")
        print(f"채널: {channels}")
        print(f"데이터 타입: {self.current_image.dtype}")
        print(f"메모리: {self.current_image.nbytes / 1024:.2f} KB")
    
    def convert_grayscale(self):
        """흑백 변환"""
        if self.current_image is None:
            return
        self.current_image = cv2.cvtColor(self.current_image, cv2.COLOR_BGR2GRAY)
        print("✓ 흑백 변환 완료")
    
    def convert_hsv(self):
        """HSV 변환"""
        if self.current_image is None:
            return
        self.current_image = cv2.cvtColor(self.current_image, cv2.COLOR_BGR2HSV)
        print("✓ HSV 변환 완료")
    
    def resize(self, width=None, height=None, ratio=None):
        """크기 조정"""
        if self.current_image is None:
            return
        
        h, w = self.current_image.shape[:2]
        
        if ratio is not None:
            new_w = int(w * ratio)
            new_h = int(h * ratio)
        elif width is not None and height is not None:
            new_w, new_h = width, height
        elif width is not None:
            new_w = width
            new_h = int(h * (width / w))
        elif height is not None:
            new_h = height
            new_w = int(w * (height / h))
        else:
            return
        
        self.current_image = cv2.resize(self.current_image, (new_w, new_h))
        print(f"✓ 크기 조정: {new_w} x {new_h}")
    
    def rotate(self, angle):
        """회전"""
        if self.current_image is None:
            return
        
        h, w = self.current_image.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        self.current_image = cv2.warpAffine(self.current_image, M, (w, h))
        print(f"✓ {angle}도 회전 완료")
    
    def flip(self, mode='horizontal'):
        """뒤집기"""
        if self.current_image is None:
            return
        
        if mode == 'horizontal':
            self.current_image = cv2.flip(self.current_image, 1)
            print("✓ 좌우 반전 완료")
        elif mode == 'vertical':
            self.current_image = cv2.flip(self.current_image, 0)
            print("✓ 상하 반전 완료")
    
    def reset(self):
        """원본으로 되돌리기"""
        if self.original_image is not None:
            self.current_image = self.original_image.copy()
            print("✓ 원본으로 복구")
    
    def save(self, output_path=None):
        """이미지 저장"""
        if self.current_image is None:
            print("저장할 이미지가 없습니다.")
            return False
        
        if output_path is None:
            name, ext = os.path.splitext(self.filename)
            output_path = f"{name}_edited{ext}"
        
        cv2.imwrite(output_path, self.current_image)
        print(f"✓ 저장 완료: {output_path}")
        return True
    
    def show_menu(self):
        """메뉴 표시"""
        print("\n" + "="*50)
        print("이미지 뷰어 - 명령어")
        print("="*50)
        print("info        - 이미지 정보")
        print("gray        - 흑백 변환")
        print("hsv         - HSV 변환")
        print("resize W H  - 크기 조정 (예: resize 800 600)")
        print("scale R     - 비율 조정 (예: scale 0.5)")
        print("rotate A    - 회전 (예: rotate 90)")
        print("flip h      - 좌우 반전")
        print("flip v      - 상하 반전")
        print("reset       - 원본 복구")
        print("save [PATH] - 저장")
        print("menu        - 메뉴 표시")
        print("quit        - 종료")
        print("="*50)
    
    def run(self, filepath):
        """대화형 실행"""
        if not self.load(filepath):
            return
        
        self.show_menu()
        
        while True:
            try:
                command = input("\n명령어> ").strip().split()
                
                if not command:
                    continue
                
                cmd = command[0].lower()
                
                if cmd == 'quit' or cmd == 'exit' or cmd == 'q':
                    print("종료합니다.")
                    break
                
                elif cmd == 'info':
                    self.show_info()
                
                elif cmd == 'gray':
                    self.convert_grayscale()
                
                elif cmd == 'hsv':
                    self.convert_hsv()
                
                elif cmd == 'resize' and len(command) == 3:
                    w, h = int(command[1]), int(command[2])
                    self.resize(width=w, height=h)
                
                elif cmd == 'scale' and len(command) == 2:
                    ratio = float(command[1])
                    self.resize(ratio=ratio)
                
                elif cmd == 'rotate' and len(command) == 2:
                    angle = float(command[1])
                    self.rotate(angle)
                
                elif cmd == 'flip' and len(command) == 2:
                    mode = 'horizontal' if command[1].lower() == 'h' else 'vertical'
                    self.flip(mode)
                
                elif cmd == 'reset':
                    self.reset()
                
                elif cmd == 'save':
                    path = command[1] if len(command) > 1 else None
                    self.save(path)
                
                elif cmd == 'menu':
                    self.show_menu()
                
                else:
                    print("알 수 없는 명령어입니다. 'menu'를 입력하세요.")
            
            except KeyboardInterrupt:
                print("\n종료합니다.")
                break
            except Exception as e:
                print(f"오류: {str(e)}")


# 테스트 코드
if __name__ == "__main__":
    print("=== 명령행 이미지 뷰어 ===\n")
    
    # 샘플 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        print("샘플 이미지 생성 중...")
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 명령행 인자로 파일 지정
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        filepath = 'sample_gradient.jpg'
        print(f"기본 파일 사용: {filepath}")
        print("사용법: python image_viewer.py [이미지파일]\n")
    
    # 뷰어 실행
    viewer = ImageViewer()
    viewer.run(filepath)