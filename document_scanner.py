# document_scanner.py
import cv2
import numpy as np
import os

class DocumentScanner:
    """문서 스캐너 - Perspective 변환으로 문서 정면화"""
    
    def __init__(self):
        self.image = None
        self.processed = None
    
    def load(self, image_path):
        """이미지 로드"""
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        print(f"이미지 로드: {image_path}")
        return True
    
    def find_document_contour(self, auto_canny=True):
        """문서 윤곽선 찾기"""
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        
        # 블러로 노이즈 제거
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # 엣지 검출
        if auto_canny:
            median = np.median(blurred)
            lower = int(max(0, 0.7 * median))
            upper = int(min(255, 1.3 * median))
            edges = cv2.Canny(blurred, lower, upper)
        else:
            edges = cv2.Canny(blurred, 50, 150)
        
        # 윤곽선 검출
        contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        
        # 면적 순 정렬
        contours = sorted(contours, key=cv2.contourArea, reverse=True)
        
        # 사각형 찾기
        for cnt in contours[:10]:  # 상위 10개만 검사
            perimeter = cv2.arcLength(cnt, closed=True)
            approx = cv2.approxPolyDP(cnt, 0.02 * perimeter, closed=True)
            
            # 4개 꼭짓점 = 사각형
            if len(approx) == 4:
                return approx, edges
        
        return None, edges
    
    def order_points(self, pts):
        """점 정렬: 좌상단, 우상단, 우하단, 좌하단"""
        rect = np.zeros((4, 2), dtype=np.float32)
        
        pts = pts.reshape(4, 2)
        
        s = pts.sum(axis=1)
        diff = np.diff(pts, axis=1)
        
        rect[0] = pts[np.argmin(s)]      # 좌상단
        rect[2] = pts[np.argmax(s)]      # 우하단
        rect[1] = pts[np.argmin(diff)]   # 우상단
        rect[3] = pts[np.argmax(diff)]   # 좌하단
        
        return rect
    
    def four_point_transform(self, points):
        """4점 Perspective 변환"""
        rect = self.order_points(points)
        (tl, tr, br, bl) = rect
        
        # 목표 너비 계산
        width_top = np.linalg.norm(tr - tl)
        width_bottom = np.linalg.norm(br - bl)
        max_width = int(max(width_top, width_bottom))
        
        # 목표 높이 계산
        height_left = np.linalg.norm(bl - tl)
        height_right = np.linalg.norm(br - tr)
        max_height = int(max(height_left, height_right))
        
        # 목표 점들
        dst = np.array([
            [0, 0],
            [max_width - 1, 0],
            [max_width - 1, max_height - 1],
            [0, max_height - 1]
        ], dtype=np.float32)
        
        # Perspective 변환
        M = cv2.getPerspectiveTransform(rect, dst)
        warped = cv2.warpPerspective(self.image, M, (max_width, max_height))
        
        return warped
    
    def scan(self, enhance=True):
        """문서 스캔"""
        # 윤곽선 찾기
        doc_contour, edges = self.find_document_contour()
        
        if doc_contour is None:
            print("문서를 찾을 수 없습니다.")
            return None, None
        
        print(f"문서 발견! (4개 꼭짓점)")
        
        # Perspective 변환
        scanned = self.four_point_transform(doc_contour)
        
        # 향상 (선택)
        if enhance:
            scanned = self.enhance_document(scanned)
        
        self.processed = scanned
        return scanned, doc_contour
    
    def enhance_document(self, image):
        """문서 향상 (밝기/대비 개선)"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # CLAHE 적용
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        
        # 이진화 (선택)
        # _, enhanced = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # 컬러로 변환
        enhanced_color = cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)
        
        return enhanced_color
    
    def visualize_detection(self, doc_contour):
        """검출 과정 시각화"""
        vis = self.image.copy()
        
        # 윤곽선 그리기
        cv2.drawContours(vis, [doc_contour], -1, (0, 255, 0), 3)
        
        # 점 표시
        for i, point in enumerate(doc_contour):
            x, y = point[0]
            cv2.circle(vis, (x, y), 10, (0, 0, 255), -1)
            cv2.putText(vis, str(i), (x + 15, y),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        return vis
    
    @staticmethod
    def create_test_photo():
        """촬영한 문서 시뮬레이션"""
        # 문서 내용
        doc = np.ones((600, 400, 3), dtype=np.uint8) * 255
        
        # 제목
        cv2.putText(doc, "INVOICE", (120, 80),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)
        
        # 구분선
        cv2.line(doc, (50, 100), (350, 100), (0, 0, 0), 2)
        
        # 내용
        lines = [
            "Date: 2026-04-15",
            "To: John Doe",
            "",
            "Item          Qty    Price",
            "Product A      2     $10.00",
            "Product B      1     $25.00",
            "",
            "Total:              $45.00"
        ]
        
        y = 150
        for line in lines:
            cv2.putText(doc, line, (60, y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (50, 50, 50), 1)
            y += 35
        
        # 배경에 배치 (기울어진)
        canvas = np.ones((800, 1000, 3), dtype=np.uint8) * 150
        
        # Perspective 변환으로 기울이기
        src_pts = np.float32([
            [0, 0],
            [400, 0],
            [400, 600],
            [0, 600]
        ])
        
        dst_pts = np.float32([
            [150, 100],
            [750, 80],
            [780, 680],
            [120, 700]
        ])
        
        M = cv2.getPerspectiveTransform(src_pts, dst_pts)
        tilted = cv2.warpPerspective(doc, M, (1000, 800))
        
        # 합성
        mask = cv2.cvtColor(tilted, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(mask, 240, 255, cv2.THRESH_BINARY_INV)
        
        canvas_copy = canvas.copy()
        canvas_copy[mask > 0] = tilted[mask > 0]
        
        cv2.imwrite('test_document_photo.jpg', canvas_copy)
        print("촬영 문서 시뮬레이션 생성: test_document_photo.jpg")
        
        return canvas_copy


# 테스트 코드
if __name__ == "__main__":
    print("=== 문서 스캐너 테스트 ===\n")
    
    # 1. 테스트 이미지 생성
    print("1. 촬영 문서 시뮬레이션 생성")
    DocumentScanner.create_test_photo()
    
    # 2. 문서 스캔
    print("\n2. 문서 스캔")
    scanner = DocumentScanner()
    scanner.load('test_document_photo.jpg')
    
    scanned, doc_contour = scanner.scan(enhance=True)
    
    if scanned is not None:
        cv2.imwrite('document_scanned.jpg', scanned)
        print("스캔 완료: document_scanned.jpg")
        
        # 검출 시각화
        vis = scanner.visualize_detection(doc_contour)
        cv2.imwrite('document_detection_vis.jpg', vis)
        
        # 비교 이미지
        h1, w1 = scanner.image.shape[:2]
        h2, w2 = scanned.shape[:2]
        
        # 크기 맞추기
        scale = min(h1 / h2, w1 / w2) * 0.8
        new_w = int(w2 * scale)
        new_h = int(h2 * scale)
        scanned_resized = cv2.resize(scanned, (new_w, new_h))
        
        comparison = np.zeros((max(h1, new_h), w1 + new_w + 20, 3), dtype=np.uint8)
        comparison[:h1, :w1] = scanner.image
        comparison[:new_h, w1+20:] = scanned_resized
        
        cv2.putText(comparison, "ORIGINAL", (10, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        cv2.putText(comparison, "SCANNED", (w1+30, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        
        cv2.imwrite('document_comparison.jpg', comparison)
    
    # 3. 다른 테스트 이미지가 있으면 스캔
    if os.path.exists('test_document.jpg'):
        print("\n3. 추가 문서 스캔")
        scanner2 = DocumentScanner()
        scanner2.load('test_document.jpg')
        
        scanned2, doc_contour2 = scanner2.scan(enhance=False)
        if scanned2 is not None:
            cv2.imwrite('document_scanned2.jpg', scanned2)
    
    print("\n문서 스캐너 테스트 완료! ✅")