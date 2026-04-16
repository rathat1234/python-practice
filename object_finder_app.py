# object_finder_app.py
import cv2
import numpy as np
import sys

class ObjectFinderApp:
    """객체 찾기 애플리케이션"""
    
    def __init__(self):
        self.scene = None
        self.template = None
    
    def load_scene(self, path):
        self.scene = cv2.imread(path)
        self.scene_gray = cv2.cvtColor(self.scene, cv2.COLOR_BGR2GRAY)
        print(f"장면 로드: {path}")
    
    def load_template(self, path):
        self.template = cv2.imread(path)
        self.template_gray = cv2.cvtColor(self.template, cv2.COLOR_BGR2GRAY)
        self.template_h, self.template_w = self.template_gray.shape
        print(f"템플릿 로드: {path}")
    
    def find_objects(self, threshold=0.8, nms_threshold=0.3):
        result = cv2.matchTemplate(self.scene_gray, self.template_gray, cv2.TM_CCOEFF_NORMED)
        
        locations = np.where(result >= threshold)
        matches = []
        
        for pt in zip(*locations[::-1]):
            matches.append((pt[0], pt[1], pt[0]+self.template_w, pt[1]+self.template_h, 
                          result[pt[1], pt[0]]))
        
        # NMS
        filtered = self.nms(matches, nms_threshold)
        
        result_img = self.scene.copy()
        for x1, y1, x2, y2, score in filtered:
            cv2.rectangle(result_img, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 3)
            cv2.putText(result_img, f"{score:.2f}", (int(x1), int(y1)-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        print(f"검출: {len(filtered)}개 객체")
        return result_img, filtered
    
    def nms(self, boxes, thresh):
        if len(boxes) == 0:
            return []
        
        boxes = np.array(boxes)
        x1, y1, x2, y2, scores = boxes[:, 0], boxes[:, 1], boxes[:, 2], boxes[:, 3], boxes[:, 4]
        area = (x2 - x1) * (y2 - y1)
        idxs = np.argsort(scores)[::-1]
        
        pick = []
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
            
            idxs = np.delete(idxs, np.concatenate(([0], np.where(overlap > thresh)[0] + 1)))
        
        return boxes[pick].tolist()


if __name__ == "__main__":
    print("=== 객체 찾기 앱 ===\n")
    
    app = ObjectFinderApp()
    
    # 테스트 이미지 사용
    if len(sys.argv) >= 3:
        app.load_scene(sys.argv[1])
        app.load_template(sys.argv[2])
    else:
        app.load_scene('multi_scene.jpg')
        app.load_template('target_template.jpg')
    
    result, objects = app.find_objects(threshold=0.7, nms_threshold=0.3)
    cv2.imwrite('object_finder_result.jpg', result)
    
    print(f"\n검출 완료: {len(objects)}개")
    print("결과 저장: object_finder_result.jpg ✅")