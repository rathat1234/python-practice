# histogram_analyzer.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

class HistogramAnalyzer:
    """히스토그램 분석 및 평활화 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def calc_histogram(self, image=None, channel=None):
        """히스토그램 계산"""
        if image is None:
            image = self.gray
        
        # 흑백 이미지
        if len(image.shape) == 2:
            hist = cv2.calcHist([image], [0], None, [256], [0, 256])
            return hist.flatten()
        
        # 컬러 이미지
        else:
            if channel is None:
                # 모든 채널
                hists = []
                for i in range(3):
                    hist = cv2.calcHist([image], [i], None, [256], [0, 256])
                    hists.append(hist.flatten())
                return hists
            else:
                # 특정 채널
                hist = cv2.calcHist([image], [channel], None, [256], [0, 256])
                return hist.flatten()
    
    def plot_histogram(self, save_path='histogram.png'):
        """히스토그램 시각화 (Matplotlib)"""
        plt.figure(figsize=(12, 4))
        
        # 흑백 히스토그램
        plt.subplot(1, 2, 1)
        hist_gray = self.calc_histogram(self.gray)
        plt.plot(hist_gray, color='black')
        plt.title('Grayscale Histogram')
        plt.xlabel('Pixel Value')
        plt.ylabel('Frequency')
        plt.xlim([0, 256])
        plt.grid(True, alpha=0.3)
        
        # 컬러 히스토그램
        plt.subplot(1, 2, 2)
        colors = ('b', 'g', 'r')
        channel_names = ('Blue', 'Green', 'Red')
        hists_color = self.calc_histogram(self.image)
        
        for i, (hist, color, name) in enumerate(zip(hists_color, colors, channel_names)):
            plt.plot(hist, color=color, label=name, alpha=0.7)
        
        plt.title('Color Histogram (BGR)')
        plt.xlabel('Pixel Value')
        plt.ylabel('Frequency')
        plt.xlim([0, 256])
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=100, bbox_inches='tight')
        plt.close()
        
        print(f"히스토그램 저장: {save_path}")
    
    def equalize_histogram(self):
        """히스토그램 평활화 (흑백)"""
        equalized = cv2.equalizeHist(self.gray)
        print("히스토그램 평활화 완료 (흑백)")
        return equalized
    
    def equalize_histogram_color(self):
        """히스토그램 평활화 (컬러)"""
        # YCrCb 색상 공간으로 변환
        ycrcb = cv2.cvtColor(self.image, cv2.COLOR_BGR2YCrCb)
        
        # Y 채널만 평활화
        ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
        
        # BGR로 다시 변환
        equalized = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
        
        print("히스토그램 평활화 완료 (컬러)")
        return equalized
    
    def apply_clahe(self, clip_limit=2.0, tile_size=8):
        """CLAHE 적용 (흑백)"""
        clahe = cv2.createCLAHE(clipLimit=clip_limit, 
                                tileGridSize=(tile_size, tile_size))
        enhanced = clahe.apply(self.gray)
        
        print(f"CLAHE 적용: clipLimit={clip_limit}, tileSize={tile_size}")
        return enhanced
    
    def apply_clahe_color(self, clip_limit=2.0, tile_size=8):
        """CLAHE 적용 (컬러)"""
        # YCrCb 변환
        ycrcb = cv2.cvtColor(self.image, cv2.COLOR_BGR2YCrCb)
        
        # Y 채널에 CLAHE
        clahe = cv2.createCLAHE(clipLimit=clip_limit, 
                                tileGridSize=(tile_size, tile_size))
        ycrcb[:, :, 0] = clahe.apply(ycrcb[:, :, 0])
        
        # BGR로 변환
        enhanced = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
        
        print(f"CLAHE 적용 (컬러): clipLimit={clip_limit}, tileSize={tile_size}")
        return enhanced
    
    def analyze_brightness(self, image=None):
        """밝기 분석"""
        if image is None:
            image = self.gray
        
        if len(image.shape) == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        mean_brightness = np.mean(image)
        std_brightness = np.std(image)
        
        # 판정
        if mean_brightness < 85:
            status = "매우 어두움"
        elif mean_brightness < 128:
            status = "약간 어두움"
        elif mean_brightness < 170:
            status = "적정"
        else:
            status = "밝음"
        
        return {
            'mean': mean_brightness,
            'std': std_brightness,
            'status': status
        }
    
    def compare_enhancements(self):
        """보정 방법 비교"""
        results = {}
        
        # 원본
        results['original'] = self.gray
        
        # 히스토그램 평활화
        results['equalized'] = self.equalize_histogram()
        
        # CLAHE (다양한 설정)
        results['clahe_mild'] = self.apply_clahe(clip_limit=1.0, tile_size=8)
        results['clahe_medium'] = self.apply_clahe(clip_limit=2.0, tile_size=8)
        results['clahe_strong'] = self.apply_clahe(clip_limit=4.0, tile_size=8)
        
        return results
    
    def create_enhancement_comparison(self, results):
        """보정 비교 그리드"""
        h, w = self.gray.shape
        
        # 2x3 그리드
        grid = np.zeros((h*2, w*3), dtype=np.uint8)
        
        positions = [
            ('original', 0, 0),
            ('equalized', 0, 1),
            ('clahe_mild', 0, 2),
            ('clahe_medium', 1, 0),
            ('clahe_strong', 1, 1),
        ]
        
        for name, row, col in positions:
            if name in results:
                y = row * h
                x = col * w
                grid[y:y+h, x:x+w] = results[name]
                
                # 라벨
                cv2.putText(grid, name.upper(), (x+10, y+30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, 255, 1)
                
                # 밝기 정보
                brightness = self.analyze_brightness(results[name])
                text = f"Mean: {brightness['mean']:.1f}"
                cv2.putText(grid, text, (x+10, y+50),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, 200, 1)
        
        return grid
    
    @staticmethod
    def create_dark_image(base_image_path):
        """어두운 테스트 이미지 생성"""
        img = cv2.imread(base_image_path)
        if img is None:
            return None
        
        # 어둡게 만들기 (50% 밝기)
        dark = (img * 0.3).astype(np.uint8)
        
        cv2.imwrite('dark_image.jpg', dark)
        print("어두운 이미지 생성: dark_image.jpg")
        return dark
    
    @staticmethod
    def create_low_contrast_image(base_image_path):
        """낮은 대비 이미지 생성"""
        img = cv2.imread(base_image_path)
        if img is None:
            return None
        
        # 대비 낮추기
        low_contrast = cv2.convertScaleAbs(img, alpha=0.5, beta=64)
        
        cv2.imwrite('low_contrast_image.jpg', low_contrast)
        print("낮은 대비 이미지 생성: low_contrast_image.jpg")
        return low_contrast


# 테스트 코드
if __name__ == "__main__":
    print("=== 히스토그램 분석기 테스트 ===\n")
    
    # 테스트 이미지 확인
    if not os.path.exists('sample_gradient.jpg'):
        from image_loader import ImageLoader
        ImageLoader.create_sample_images()
    
    # 1. 어두운 이미지 생성
    print("1. 테스트 이미지 생성")
    HistogramAnalyzer.create_dark_image('sample_colorbar.jpg')
    HistogramAnalyzer.create_low_contrast_image('sample_colorbar.jpg')
    
    # 2. 히스토그램 분석
    print("\n2. 히스토그램 분석")
    analyzer = HistogramAnalyzer('dark_image.jpg')
    
    # 밝기 분석
    brightness_info = analyzer.analyze_brightness()
    print(f"\n원본 이미지 밝기:")
    print(f"  평균: {brightness_info['mean']:.2f}")
    print(f"  표준편차: {brightness_info['std']:.2f}")
    print(f"  상태: {brightness_info['status']}")
    
    # 히스토그램 시각화
    analyzer.plot_histogram('histogram_dark.png')
    
    # 3. 히스토그램 평활화
    print("\n3. 히스토그램 평활화")
    equalized_gray = analyzer.equalize_histogram()
    cv2.imwrite('equalized_gray.jpg', equalized_gray)
    
    equalized_color = analyzer.equalize_histogram_color()
    cv2.imwrite('equalized_color.jpg', equalized_color)
    
    # 평활화 후 밝기 분석
    brightness_eq = analyzer.analyze_brightness(equalized_gray)
    print(f"\n평활화 후 밝기:")
    print(f"  평균: {brightness_eq['mean']:.2f}")
    print(f"  상태: {brightness_eq['status']}")
    
    # 4. CLAHE 적용
    print("\n4. CLAHE 적용")
    clahe_result = analyzer.apply_clahe(clip_limit=2.0, tile_size=8)
    cv2.imwrite('clahe_result.jpg', clahe_result)
    
    clahe_color = analyzer.apply_clahe_color(clip_limit=2.0, tile_size=8)
    cv2.imwrite('clahe_color.jpg', clahe_color)
    
    # 5. 보정 방법 비교
    print("\n5. 보정 방법 비교")
    results = analyzer.compare_enhancements()
    grid = analyzer.create_enhancement_comparison(results)
    cv2.imwrite('enhancement_comparison.jpg', grid)
    
    # 각 결과의 히스토그램
    for name, img in results.items():
        analyzer_temp = HistogramAnalyzer.__new__(HistogramAnalyzer)
        analyzer_temp.image = None
        analyzer_temp.gray = img
        analyzer_temp.plot_histogram(f'histogram_{name}.png')
    
    # 6. 낮은 대비 이미지 처리
    print("\n6. 낮은 대비 이미지 처리")
    analyzer_lc = HistogramAnalyzer('low_contrast_image.jpg')
    
    lc_equalized = analyzer_lc.equalize_histogram()
    cv2.imwrite('low_contrast_equalized.jpg', lc_equalized)
    
    lc_clahe = analyzer_lc.apply_clahe(clip_limit=3.0, tile_size=8)
    cv2.imwrite('low_contrast_clahe.jpg', lc_clahe)
    
    print("\n히스토그램 분석 테스트 완료! ✅")