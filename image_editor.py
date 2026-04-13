# image_editor.py
import cv2
import numpy as np
from datetime import datetime

class ImageEditor:
    """이미지 편집 클래스 (픽셀 조작, 그리기)"""
    
    def __init__(self, width=800, height=600, bg_color=(255, 255, 255)):
        """빈 캔버스 생성"""
        self.canvas = np.full((height, width, 3), bg_color, dtype=np.uint8)
        self.height, self.width = height, width
    
    def load_image(self, image_path):
        """이미지 불러오기"""
        img = cv2.imread(image_path)
        if img is not None:
            self.canvas = img
            self.height, self.width = img.shape[:2]
            print(f"이미지 로드: {image_path}")
        return img is not None
    
    def draw_line(self, start, end, color=(0, 0, 255), thickness=2):
        """선 그리기"""
        cv2.line(self.canvas, start, end, color, thickness)
    
    def draw_rectangle(self, top_left, bottom_right, color=(0, 255, 0), thickness=2, filled=False):
        """사각형 그리기"""
        thick = -1 if filled else thickness
        cv2.rectangle(self.canvas, top_left, bottom_right, color, thick)
    
    def draw_circle(self, center, radius, color=(255, 0, 0), thickness=2, filled=False):
        """원 그리기"""
        thick = -1 if filled else thickness
        cv2.circle(self.canvas, center, radius, color, thick)
    
    def draw_text(self, text, position, font_scale=1.0, color=(0, 0, 0), thickness=2):
        """텍스트 그리기"""
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(self.canvas, text, position, font, font_scale, color, thickness)
    
    def add_watermark(self, text, position='bottom-right', opacity=0.5):
        """워터마크 추가"""
        # 오버레이 생성
        overlay = self.canvas.copy()
        
        # 위치 계산
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1.0
        thickness = 2
        (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
        
        if position == 'bottom-right':
            x = self.width - text_width - 20
            y = self.height - 20
        elif position == 'bottom-left':
            x = 20
            y = self.height - 20
        elif position == 'top-right':
            x = self.width - text_width - 20
            y = text_height + 20
        elif position == 'top-left':
            x = 20
            y = text_height + 20
        else:
            x, y = 20, self.height - 20
        
        # 텍스트 그리기
        cv2.putText(overlay, text, (x, y), font, font_scale, (255, 255, 255), thickness)
        
        # 블렌딩
        cv2.addWeighted(overlay, opacity, self.canvas, 1 - opacity, 0, self.canvas)
    
    def set_pixel(self, x, y, color):
        """픽셀 값 설정"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.canvas[y, x] = color
    
    def get_pixel(self, x, y):
        """픽셀 값 가져오기"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.canvas[y, x]
        return None
    
    def draw_grid(self, step=50, color=(200, 200, 200), thickness=1):
        """격자 그리기"""
        # 세로선
        for x in range(0, self.width, step):
            cv2.line(self.canvas, (x, 0), (x, self.height), color, thickness)
        
        # 가로선
        for y in range(0, self.height, step):
            cv2.line(self.canvas, (0, y), (self.width, y), color, thickness)
    
    def draw_border(self, thickness=5, color=(0, 0, 0)):
        """테두리 그리기"""
        cv2.rectangle(self.canvas, (0, 0), (self.width-1, self.height-1), color, thickness)
    
    def draw_gradient(self, direction='horizontal', color1=(0, 0, 255), color2=(255, 0, 0)):
        """그라데이션 그리기"""
        for i in range(self.width if direction == 'horizontal' else self.height):
            ratio = i / (self.width if direction == 'horizontal' else self.height)
            b = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            r = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            
            if direction == 'horizontal':
                self.canvas[:, i] = [b, g, r]
            else:
                self.canvas[i, :] = [b, g, r]
    
    def save(self, filename=None):
        """이미지 저장"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"edited_{timestamp}.jpg"
        cv2.imwrite(filename, self.canvas)
        print(f"저장 완료: {filename}")
        return filename
    
    def show(self):
        """현재 캔버스 반환"""
        return self.canvas


# 테스트 코드
if __name__ == "__main__":
    print("=== 이미지 에디터 테스트 ===\n")
    
    # 1. 빈 캔버스에 도형 그리기
    print("1. 도형 그리기 테스트")
    editor = ImageEditor(width=800, height=600, bg_color=(255, 255, 255))
    
    # 격자
    editor.draw_grid(step=50)
    
    # 선
    editor.draw_line((100, 100), (700, 500), color=(255, 0, 0), thickness=3)
    
    # 사각형
    editor.draw_rectangle((150, 150), (350, 250), color=(0, 255, 0), thickness=2)
    editor.draw_rectangle((400, 150), (600, 250), color=(0, 0, 255), filled=True)
    
    # 원
    editor.draw_circle((250, 400), 80, color=(255, 0, 255), thickness=3)
    editor.draw_circle((550, 400), 60, color=(0, 255, 255), filled=True)
    
    # 텍스트
    editor.draw_text("OpenCV Drawing", (250, 50), font_scale=1.5, color=(0, 0, 0), thickness=3)
    
    # 테두리
    editor.draw_border(thickness=5, color=(0, 0, 0))
    
    editor.save('editor_shapes.jpg')
    
    # 2. 그라데이션
    print("\n2. 그라데이션 테스트")
    editor2 = ImageEditor(800, 600)
    editor2.draw_gradient(direction='horizontal', color1=(255, 0, 0), color2=(0, 0, 255))
    editor2.draw_text("Gradient", (300, 300), font_scale=2, color=(255, 255, 255), thickness=3)
    editor2.save('editor_gradient.jpg')
    
    # 3. 워터마크
    print("\n3. 워터마크 추가 테스트")
    if cv2.imread('sample_gradient.jpg') is not None:
        editor3 = ImageEditor()
        editor3.load_image('sample_gradient.jpg')
        editor3.add_watermark("© 2026 My Work", position='bottom-right', opacity=0.7)
        editor3.save('editor_watermark.jpg')
    
    # 4. 복합 그리기
    print("\n4. 복합 디자인")
    editor4 = ImageEditor(600, 400, bg_color=(240, 240, 240))
    
    # 제목
    editor4.draw_text("Image Editor Demo", (120, 60), font_scale=1.5, color=(50, 50, 50), thickness=3)
    
    # 다양한 도형
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]
    for i, color in enumerate(colors):
        x = 80 + (i % 3) * 160
        y = 150 + (i // 3) * 120
        editor4.draw_circle((x, y), 40, color=color, filled=True)
        editor4.draw_rectangle((x-35, y+60), (x+35, y+90), color=color, thickness=2)
    
    editor4.draw_border(thickness=3, color=(100, 100, 100))
    editor4.save('editor_demo.jpg')
    
    # 5. 픽셀 조작
    print("\n5. 픽셀 조작 테스트")
    editor5 = ImageEditor(400, 400, bg_color=(255, 255, 255))
    
    # 랜덤 픽셀
    import random
    for _ in range(5000):
        x = random.randint(0, 399)
        y = random.randint(0, 399)
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        editor5.set_pixel(x, y, color)
    
    editor5.save('editor_pixels.jpg')
    
    print("\n이미지 에디터 테스트 완료! ✅")