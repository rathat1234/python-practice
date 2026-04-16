# multi_template_matcher.py
import cv2
import numpy as np

class MultiTemplateMatcher:
    """다중 객체 템플릿 매칭"""
    
    def __init__(self, image_path):
        self.image = cv2.imread(image_path)
        self.gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        print(f"이미지 로드: {image_path}")
    
    def match_multiple(self, template_path, threshold=0.8):
        """임계값 기반 다중 검출"""
        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        h, w = template.shape
        
        result = cv2.matchTemplate(self.gray, template, cv2.TM_CCOEFF_NORMED)
        
        # 임계값 이상인 모든 위치
        locations = np.where(result >= threshold)
        
        matches = []
        for pt in zip(*locations[::-1]):
            matches.append((pt[0], pt[1], pt[0]+w, pt[1]+h, result[pt[1], pt[0]]))
        
        print(f"검출: {len(matches)}개 (임계값={threshold})")
        return matches
    
    def nms(self, boxes, overlap_thresh=0.3):
        """Non-Maximum Suppression"""
        if len(boxes) == 0:
            return []
        
        boxes = np.array(boxes)
        pick = []
        
        x1 = boxes[:, 0]
        y1 = boxes[:, 1]
        x2 = boxes[:, 2]
        y2 = boxes[:, 3]
        scores = boxes[:, 4]
        
        area = (x2 - x1) * (y2 - y1)
        idxs = np.argsort(scores)[::-1]
        
        while len(idxs) > 0:
            i = idxs[0]
            pick.append(i)
            
            xx1 = np.maximum(x1[i], x1[idxs[1:]])
            yy1 = np.maximum(y1[i], y1[idxs[1:]])
            xx2 = np.minimum(x2[i], x2[idxs[1:]])
            yy2 = np.minimum(y2[i], y2[idxs[1:]])
            
            w = np.maximum(0, xx2 - xx1)
            h = np.maximum(0, yy2 - yy1)
            
            overlap = (w * h) / area[idxs[1:]]
            
            idxs = np.delete(idxs, np.concatenate(([0], np.where(overlap > overlap_thresh)[0] + 1)))
        
        return boxes[pick].tolist()
    
    def match_multiscale(self, template_path, scales=[0.5, 0.75, 1.0, 1.25, 1.5], threshold=0.8):
        """다중 스케일 매칭"""
        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        all_matches = []
        
        for scale in scales:
            resized = cv2.resize(template, None, fx=scale, fy=scale)
            h, w = resized.shape
            
            if h > self.gray.shape[0] or w > self.gray.shape[1]:
                continue
            
            result = cv2.matchTemplate(self.gray, resized, cv2.TM_CCOEFF_NORMED)
            locations = np.where(result >= threshold)
            
            for pt in zip(*locations[::-1]):
                all_matches.append((pt[0], pt[1], pt[0]+w, pt[1]+h, result[pt[1], pt[0]]))
        
        print(f"다중 스케일 검출: {len(all_matches)}개")
        return all_matches
    
    def draw_matches(self, matches, color=(0, 255, 0)):
        """매칭 결과 그리기"""
        result = self.image.copy()
        for match in matches:
            x1, y1, x2, y2, score = match
            cv2.rectangle(result, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
            cv2.putText(result, f"{score:.2f}", (int(x1), int(y1)-5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        return result
    
    @staticmethod
    def create_multi_scene():
        """다중 객체 테스트 장면"""
        scene = np.ones((600, 800, 3), dtype=np.uint8) * 200
        
        # 여러 개의 같은 객체 배치
        positions = [(100, 100), (350, 100), (600, 100),
                    (100, 350), (350, 350), (600, 350)]
        
        for x, y in positions:
            cv2.circle(scene, (x, y), 40, (0, 0, 255), -1)
            cv2.circle(scene, (x, y), 25, (255, 255, 255), -1)
            cv2.putText(scene, "X", (x-12, y+10),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        cv2.imwrite('multi_scene.jpg', scene)
        return scene
    
    @staticmethod
    def create_target_template():
        """검색 대상 템플릿"""
        template = np.ones((100, 100, 3), dtype=np.uint8) * 200
        cv2.circle(template, (50, 50), 40, (0, 0, 255), -1)
        cv2.circle(template, (50, 50), 25, (255, 255, 255), -1)
        cv2.putText(template, "X", (38, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.imwrite('target_template.jpg', template)
        return template


if __name__ == "__main__":
    print("=== 다중 템플릿 매칭 테스트 ===\n")
    
    # 테스트 이미지 생성
    MultiTemplateMatcher.create_multi_scene()
    MultiTemplateMatcher.create_target_template()
    
    matcher = MultiTemplateMatcher('multi_scene.jpg')
    
    # 다중 검출
    matches = matcher.match_multiple('target_template.jpg', threshold=0.7)
    result_before = matcher.draw_matches(matches, color=(255, 0, 0))
    cv2.imwrite('multi_before_nms.jpg', result_before)
    print(f"NMS 전: {len(matches)}개")
    
    # NMS 적용
    filtered = matcher.nms(matches, overlap_thresh=0.3)
    result_after = matcher.draw_matches(filtered, color=(0, 255, 0))
    cv2.imwrite('multi_after_nms.jpg', result_after)
    print(f"NMS 후: {len(filtered)}개")
    
    # 다중 스케일
    matches_scale = matcher.match_multiscale('target_template.jpg', threshold=0.7)
    filtered_scale = matcher.nms(matches_scale, overlap_thresh=0.3)
    result_scale = matcher.draw_matches(filtered_scale, color=(0, 255, 255))
    cv2.imwrite('multi_scale.jpg', result_scale)
    
    print("\n다중 템플릿 매칭 완료! ✅")