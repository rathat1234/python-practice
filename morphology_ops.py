# morphology_ops.py
import cv2
import numpy as np
import os

class MorphologyOps:
    """모폴로지 연산 클래스"""
    
    def __init__(self, image_path=None):
        if image_path:
            self.image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if self.image is None:
                raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
            
            # 이진화 (임계값 적용)
            _, self.binary = cv2.threshold(self.image, 127, 255, cv2.THRESH_BINARY)
            print(f"이미지 로드 및 이진화: {image_path}")
        else:
            self.image = None
            self.binary = None
    
    def get_kernel(self, shape='rect', size=5):
        """구조 요소(커널) 생성"""
        if shape == 'rect':
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (size, size))
        elif shape == 'ellipse':
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))
        elif shape == 'cross':
            kernel = cv2.getStructuringElement(cv2.MORPH_CROSS, (size, size))
        else:
            kernel = np.ones((size, size), np.uint8)
        
        return kernel
    
    def erode(self, iterations=1, kernel_size=5, kernel_shape='rect'):
        """침식"""
        kernel = self.get_kernel(kernel_shape, kernel_size)
        eroded = cv2.erode(self.binary, kernel, iterations=iterations)
        
        print(f"Erosion: iterations={iterations}, kernel={kernel_size}")
        return eroded
    
    def dilate(self, iterations=1, kernel_size=5, kernel_shape='rect'):
        """팽창"""
        kernel = self.get_kernel(kernel_shape, kernel_size)
        dilated = cv2.dilate(self.binary, kernel, iterations=iterations)
        
        print(f"Dilation: iterations={iterations}, kernel={kernel_size}")
        return dilated
    
    def opening(self, kernel_size=5, kernel_shape='rect'):
        """열림 (Erosion → Dilation)"""
        kernel = self.get_kernel(kernel_shape, kernel_size)
        opened = cv2.morphologyEx(self.binary, cv2.MORPH_OPEN, kernel)
        
        print(f"Opening: kernel={kernel_size}")
        return opened
    
    def closing(self, kernel_size=5, kernel_shape='rect'):
        """닫힘 (Dilation → Erosion)"""
        kernel = self.get_kernel(kernel_shape, kernel_size)
        closed = cv2.morphologyEx(self.binary, cv2.MORPH_CLOSE, kernel)
        
        print(f"Closing: kernel={kernel_size}")
        return closed
    
    def gradient(self, kernel_size=5):
        """모폴로지 그래디언트 (Dilation - Erosion)"""
        kernel = self.get_kernel('rect', kernel_size)
        gradient = cv2.morphologyEx(self.binary, cv2.MORPH_GRADIENT, kernel)
        
        print(f"Morphological Gradient: kernel={kernel_size}")
        return gradient
    
    def tophat(self, kernel_size=9):
        """Top Hat (원본 - Opening)"""
        kernel = self.get_kernel('rect', kernel_size)
        tophat = cv2.morphologyEx(self.binary, cv2.MORPH_TOPHAT, kernel)
        
        print(f"Top Hat: kernel={kernel_size}")
        return tophat
    
    def blackhat(self, kernel_size=9):
        """Black Hat (Closing - 원본)"""
        kernel = self.get_kernel('rect', kernel_size)
        blackhat = cv2.morphologyEx(self.binary, cv2.MORPH_BLACKHAT, kernel)
        
        print(f"Black Hat: kernel={kernel_size}")
        return blackhat
    
    def compare_all_ops(self, kernel_size=5):
        """모든 모폴로지 연산 비교"""
        results = {}
        
        results['original'] = self.binary
        results['erode'] = self.erode(iterations=1, kernel_size=kernel_size)
        results['dilate'] = self.dilate(iterations=1, kernel_size=kernel_size)
        results['opening'] = self.opening(kernel_size=kernel_size)
        results['closing'] = self.closing(kernel_size=kernel_size)
        results['gradient'] = self.gradient(kernel_size=kernel_size)
        
        return results
    
    def create_comparison_grid(self, results):
        """비교 그리드 생성"""
        h, w = self.binary.shape
        
        # 2x3 그리드
        grid = np.zeros((h*2, w*3), dtype=np.uint8)
        
        positions = [
            ('original', 0, 0),
            ('erode', 0, 1),
            ('dilate', 0, 2),
            ('opening', 1, 0),
            ('closing', 1, 1),
            ('gradient', 1, 2),
        ]
        
        for name, row, col in positions:
            if name in results:
                y = row * h
                x = col * w
                grid[y:y+h, x:x+w] = results[name]
                
                cv2.putText(grid, name.upper(), (x+10, y+30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, 255, 1)
        
        return grid
    
    @staticmethod
    def create_noisy_binary_image():
        """노이즈가 있는 이진 이미지 생성"""
        # 깨끗한 도형들
        img = np.zeros((400, 600), dtype=np.uint8)
        
        # 큰 원
        cv2.circle(img, (150, 200), 80, 255, -1)
        
        # 큰 사각형
        cv2.rectangle(img, (300, 100), (500, 300), 255, -1)
        
        # 작은 노이즈 추가 (salt & pepper)
        noise_count = 2000
        for _ in range(noise_count):
            x = np.random.randint(0, 600)
            y = np.random.randint(0, 400)
            img[y, x] = 255 if img[y, x] == 0 else 0
        
        cv2.imwrite('noisy_binary.jpg', img)
        print("노이즈 이진 이미지 생성: noisy_binary.jpg")
        return img
    
    @staticmethod
    def create_text_image():
        """텍스트 이미지 생성 (모폴로지 테스트용)"""
        img = np.zeros((200, 600), dtype=np.uint8)
        
        cv2.putText(img, "MORPHOLOGY TEST", (50, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, 255, 3)
        
        cv2.imwrite('text_image.jpg', img)
        print("텍스트 이미지 생성: text_image.jpg")
        return img


# 테스트 코드
if __name__ == "__main__":
    print("=== 모폴로지 연산 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 테스트 이미지 생성")
    MorphologyOps.create_noisy_binary_image()
    MorphologyOps.create_text_image()
    
    # 2. 노이즈 제거 (Opening)
    print("\n2. 노이즈 제거 테스트")
    morph = MorphologyOps('noisy_binary.jpg')
    
    # Opening으로 노이즈 제거
    cleaned = morph.opening(kernel_size=3)
    cv2.imwrite('cleaned_opening.jpg', cleaned)
    
    # 3. 구멍 메우기 (Closing)
    print("\n3. 구멍 메우기 테스트")
    # 구멍 있는 이미지 생성
    img_holes = morph.binary.copy()
    # 랜덤 구멍 생성
    for _ in range(500):
        x = np.random.randint(0, 600)
        y = np.random.randint(0, 400)
        if img_holes[y, x] == 255:
            cv2.circle(img_holes, (x, y), 2, 0, -1)
    
    cv2.imwrite('image_with_holes.jpg', img_holes)
    
    morph_holes = MorphologyOps.__new__(MorphologyOps)
    morph_holes.binary = img_holes
    
    filled = morph_holes.closing(kernel_size=5)
    cv2.imwrite('filled_closing.jpg', filled)
    
    # 4. 모든 연산 비교
    print("\n4. 모든 모폴로지 연산 비교")
    results = morph.compare_all_ops(kernel_size=5)
    grid = morph.create_comparison_grid(results)
    cv2.imwrite('morphology_comparison.jpg', grid)
    
    # 5. 텍스트 처리
    print("\n5. 텍스트 이미지 처리")
    morph_text = MorphologyOps('text_image.jpg')
    
    # 굵게 (Dilation)
    thick = morph_text.dilate(iterations=2, kernel_size=3)
    cv2.imwrite('text_thick.jpg', thick)
    
    # 얇게 (Erosion)
    thin = morph_text.erode(iterations=1, kernel_size=3)
    cv2.imwrite('text_thin.jpg', thin)
    
    # 윤곽선 (Gradient)
    outline = morph_text.gradient(kernel_size=3)
    cv2.imwrite('text_outline.jpg', outline)
    
    # 6. 다양한 커널 모양 비교
    print("\n6. 커널 모양 비교")
    for shape in ['rect', 'ellipse', 'cross']:
        result = morph.opening(kernel_size=5, kernel_shape=shape)
        cv2.imwrite(f'opening_{shape}.jpg', result)
    
    # 7. Iteration 비교
    print("\n7. Iteration 비교")
    for i in [1, 2, 3, 5]:
        eroded = morph.erode(iterations=i, kernel_size=5)
        cv2.imwrite(f'eroded_iter{i}.jpg', eroded)
    
    print("\n모폴로지 연산 테스트 완료! ✅")