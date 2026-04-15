# perspective_transform.py
import cv2
import numpy as np
import os

class PerspectiveTransform:
    """Perspective 변환 클래스"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"이미지를 불러올 수 없습니다: {image_path}")
        
        self.height, self.width = self.image.shape[:2]
        print(f"이미지 로드: {image_path} ({self.width}x{self.height})")
    
    def transform_4points(self, src_points, dst_width, dst_height):
        """4점 기반 Perspective 변환"""
        src_pts = np.float32(src_points)
        
        # 목표 사각형 (정면)
        dst_pts = np.float32([
            [0, 0],                        # 좌상단
            [dst_width - 1, 0],            # 우상단
            [dst_width - 1, dst_height - 1], # 우하단
            [0, dst_height - 1]            # 좌하단
        ])
        
        M = cv2.getPerspectiveTransform(src_pts, dst_pts)
        transformed = cv2.warpPerspective(self.image, M, (dst_width, dst_height))
        
        print(f"Perspective 변환: {dst_width}x{dst_height}")
        return transformed, M
    
    def auto_perspective(self, src_points):
        """자동 크기 계산 Perspective 변환"""
        src_pts = np.float32(src_points)
        
        # 거리 계산
        width_top = np.linalg.norm(src_pts[0] - src_pts[1])
        width_bottom = np.linalg.norm(src_pts[3] - src_pts[2])
        max_width = int(max(width_top, width_bottom))
        
        height_left = np.linalg.norm(src_pts[0] - src_pts[3])
        height_right = np.linalg.norm(src_pts[1] - src_pts[2])
        max_height = int(max(height_left, height_right))
        
        # 변환
        dst_pts = np.float32([
            [0, 0],
            [max_width - 1, 0],
            [max_width - 1, max_height - 1],
            [0, max_height - 1]
        ])
        
        M = cv2.getPerspectiveTransform(src_pts, dst_pts)
        transformed = cv2.warpPerspective(self.image, M, (max_width, max_height))
        
        print(f"자동 Perspective 변환: {max_width}x{max_height}")
        return transformed, M
    
    def inverse_transform(self, M, width, height):
        """역변환"""
        M_inv = np.linalg.inv(M)
        result = cv2.warpPerspective(self.image, M_inv, (width, height))
        
        print("역변환 완료")
        return result
    
    def birds_eye_view(self, roi_ratio=0.6):
        """조감도 (Bird's Eye View)"""
        # ROI 영역 설정
        w, h = self.width, self.height
        roi_w = int(w * roi_ratio)
        roi_h = int(h * 0.8)
        
        offset_x = (w - roi_w) // 2
        offset_y = int(h * 0.2)
        
        # 사다리꼴 → 사각형
        src_pts = np.float32([
            [offset_x, offset_y],                    # 좌상단
            [offset_x + roi_w, offset_y],            # 우상단
            [w - 1, h - 1],                          # 우하단
            [0, h - 1]                               # 좌하단
        ])
        
        dst_pts = np.float32([
            [0, 0],
            [w - 1, 0],
            [w - 1, h - 1],
            [0, h - 1]
        ])
        
        M = cv2.getPerspectiveTransform(src_pts, dst_pts)
        bev = cv2.warpPerspective(self.image, M, (w, h))
        
        print("조감도 변환 완료")
        return bev, M
    
    @staticmethod
    def order_points(pts):
        """4개 점을 좌상단→우상단→우하단→좌하단 순으로 정렬"""
        # 좌표 합
        s = pts.sum(axis=1)
        diff = np.diff(pts, axis=1)
        
        rect = np.zeros((4, 2), dtype=np.float32)
        
        rect[0] = pts[np.argmin(s)]      # 좌상단 (x+y 최소)
        rect[2] = pts[np.argmax(s)]      # 우하단 (x+y 최대)
        rect[1] = pts[np.argmin(diff)]   # 우상단 (x-y 최소)
        rect[3] = pts[np.argmax(diff)]   # 좌하단 (x-y 최대)
        
        return rect
    
    @staticmethod
    def visualize_transform(original, transformed, src_points, title="Perspective Transform"):
        """변환 시각화"""
        # 원본에 점과 선 표시
        vis_orig = original.copy()
        src_pts = np.array(src_points, dtype=np.int32)
        
        # 사각형 그리기
        cv2.polylines(vis_orig, [src_pts], isClosed=True, color=(0, 255, 0), thickness=3)
        
        # 점 표시
        for i, (x, y) in enumerate(src_pts):
            cv2.circle(vis_orig, (x, y), 8, (0, 0, 255), -1)
            cv2.putText(vis_orig, str(i), (x+15, y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # 나란히 배치
        h1, w1 = vis_orig.shape[:2]
        h2, w2 = transformed.shape[:2]
        
        max_h = max(h1, h2)
        combined = np.zeros((max_h, w1 + w2, 3), dtype=np.uint8)
        combined[:h1, :w1] = vis_orig
        combined[:h2, w1:] = transformed
        
        # 라벨
        cv2.putText(combined, "ORIGINAL", (10, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        cv2.putText(combined, title.upper(), (w1+10, 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        
        return combined
    
    @staticmethod
    def create_test_document():
        """테스트용 문서 이미지 생성 (기울어진 사각형)"""
        # 배경
        canvas = np.ones((600, 800, 3), dtype=np.uint8) * 200
        
        # 기울어진 문서 (사다리꼴)
        doc_pts = np.array([
            [150, 100],
            [650, 80],
            [680, 520],
            [120, 500]
        ], dtype=np.int32)
        
        # 문서 영역 (흰색)
        cv2.fillPoly(canvas, [doc_pts], (255, 255, 255))
        
        # 테두리
        cv2.polylines(canvas, [doc_pts], isClosed=True, color=(0, 0, 0), thickness=3)
        
        # 텍스트 추가
        cv2.putText(canvas, "DOCUMENT", (300, 250),
                   cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
        cv2.putText(canvas, "This is a test", (280, 320),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 100, 100), 2)
        
        # 격자 무늬
        for i in range(150, 500, 50):
            cv2.line(canvas, (200, i), (600, i), (220, 220, 220), 1)
        
        cv2.imwrite('test_document.jpg', canvas)
        print("테스트 문서 생성: test_document.jpg")
        
        return canvas, doc_pts


# 테스트 코드
if __name__ == "__main__":
    print("=== Perspective 변환 테스트 ===\n")
    
    # 1. 테스트 문서 생성
    print("1. 테스트 문서 생성")
    doc_image, doc_points = PerspectiveTransform.create_test_document()
    
    # 2. Perspective 변환 기본
    print("\n2. 기본 Perspective 변환")
    persp = PerspectiveTransform('test_document.jpg')
    
    # 문서 영역 정면화
    warped, M = persp.transform_4points(doc_points, dst_width=500, dst_height=400)
    cv2.imwrite('perspective_warped.jpg', warped)
    
    # 시각화
    vis = PerspectiveTransform.visualize_transform(persp.image, warped, 
                                                    doc_points, "Warped")
    cv2.imwrite('perspective_vis.jpg', vis)
    
    print(f"\n변환 행렬 M:\n{M}")
    
    # 3. 자동 크기 계산
    print("\n3. 자동 크기 Perspective 변환")
    auto_warped, M_auto = persp.auto_perspective(doc_points)
    cv2.imwrite('perspective_auto.jpg', auto_warped)
    
    # 4. 역변환
    print("\n4. 역변환")
    inv_warped = persp.inverse_transform(M, persp.width, persp.height)
    cv2.imwrite('perspective_inverse.jpg', inv_warped)
    
    # 5. 조감도 변환
    print("\n5. 조감도 (Bird's Eye View)")
    if os.path.exists('sample_gradient.jpg'):
        persp_bev = PerspectiveTransform('sample_gradient.jpg')
        bev, M_bev = persp_bev.birds_eye_view(roi_ratio=0.7)
        cv2.imwrite('perspective_birds_eye.jpg', bev)
    
    # 6. 다양한 각도 문서
    print("\n6. 다양한 각도 문서 변환")
    
    # 극단적인 각도
    extreme_pts = [
        [100, 50],
        [700, 150],
        [650, 550],
        [50, 450]
    ]
    
    canvas2 = np.ones((600, 800, 3), dtype=np.uint8) * 200
    cv2.fillPoly(canvas2, [np.array(extreme_pts, dtype=np.int32)], (255, 255, 255))
    cv2.polylines(canvas2, [np.array(extreme_pts, dtype=np.int32)], True, (0, 0, 0), 3)
    cv2.putText(canvas2, "EXTREME ANGLE", (250, 300),
               cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)
    
    cv2.imwrite('test_extreme.jpg', canvas2)
    
    persp_extreme = PerspectiveTransform('test_extreme.jpg')
    extreme_warped, _ = persp_extreme.auto_perspective(extreme_pts)
    cv2.imwrite('perspective_extreme_warped.jpg', extreme_warped)
    
    # 7. 점 정렬 테스트
    print("\n7. 점 정렬 테스트")
    random_pts = np.array([
        [300, 400],  # 좌하단
        [100, 100],  # 좌상단
        [500, 450],  # 우하단
        [450, 80]    # 우상단
    ], dtype=np.float32)
    
    ordered = PerspectiveTransform.order_points(random_pts)
    print(f"원본 점:\n{random_pts}")
    print(f"정렬된 점:\n{ordered}")
    
    print("\nPerspective 변환 테스트 완료! ✅")