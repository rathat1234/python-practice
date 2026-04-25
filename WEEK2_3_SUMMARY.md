\# Week 2-3 완전 총정리



\## 📅 학습 기간

2026년 4월 13일 \~ 4월 26일 (14일)



\---



\## 📚 Day별 학습 내용



\### Week 2 (Day 4-10)



\#### \*\*Day 4 (4/13): Git 복습 + OpenCV 시작\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- Git branch, merge, conflict 해결

\- OpenCV 설치 및 기초

\- 이미지 I/O (imread, imwrite)

\- 색상 변환 (BGR↔RGB, Grayscale, HSV)



\*\*마스터한 함수:\*\*

```python

cv2.imread(), cv2.imwrite()

cv2.cvtColor()

cv2.imshow(), cv2.waitKey()

```



\*\*핵심 개념:\*\*

\- 이미지 = NumPy 배열 (H×W×C)

\- BGR 순서 (OpenCV 기본)

\- HSV 색상 공간



\---



\#### \*\*Day 5 (4/14): 이미지 처리 기초\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- 이미지 크기 조정 (resize)

\- 회전 (rotate), 반전 (flip)

\- 자르기 (crop)

\- 도형 그리기 (rectangle, circle, line)

\- 텍스트 추가 (putText)



\*\*마스터한 함수:\*\*

```python

cv2.resize()

cv2.getRotationMatrix2D(), cv2.warpAffine()

cv2.flip()

cv2.rectangle(), cv2.circle(), cv2.line()

cv2.putText()

```



\*\*핵심 개념:\*\*

\- 보간법 (INTER\_LINEAR, INTER\_CUBIC)

\- 회전 행렬 (2×3)

\- NumPy 슬라이싱



\---



\#### \*\*Day 6-1 (4/15): 필터링\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- HSV 색상 검출 (inRange)

\- 블러 (Gaussian, Median, Bilateral, Average)

\- 엣지 검출 (Sobel, Laplacian, Canny)

\- 히스토그램 (equalizeHist, CLAHE)

\- 모폴로지 (Erosion, Dilation, Opening, Closing)



\*\*마스터한 함수:\*\*

```python

cv2.inRange()

cv2.GaussianBlur(), cv2.medianBlur(), cv2.bilateralFilter()

cv2.Canny(), cv2.Sobel(), cv2.Laplacian()

cv2.equalizeHist(), cv2.createCLAHE()

cv2.erode(), cv2.dilate(), cv2.morphologyEx()

cv2.getStructuringElement()

```



\*\*핵심 개념:\*\*

\- HSV 범위 (H:0-179, S:0-255, V:0-255)

\- Canny 엣지 = 최고

\- CLAHE > equalizeHist

\- 모폴로지: Opening(노이즈 제거), Closing(구멍 메우기)



\---



\#### \*\*Day 6-2 (4/15): 변환 \& 윤곽선\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- Affine 변환 (이동, 회전, 크기, 전단, 반사)

\- Perspective 변환 (4점 원근)

\- 윤곽선 검출 (findContours)

\- 바운딩 (boundingRect, minAreaRect, minEnclosingCircle)

\- 도형 인식 (approxPolyDP)



\*\*마스터한 함수:\*\*

```python

cv2.getAffineTransform(), cv2.warpAffine()

cv2.getPerspectiveTransform(), cv2.warpPerspective()

cv2.findContours(), cv2.drawContours()

cv2.approxPolyDP(), cv2.arcLength(), cv2.contourArea()

cv2.boundingRect(), cv2.minAreaRect(), cv2.minEnclosingCircle()

cv2.moments()

```



\*\*핵심 개념:\*\*

\- Affine: 3점, 평행선 유지

\- Perspective: 4점, 평행선 안 유지

\- 윤곽선 모드 (EXTERNAL, LIST, TREE)

\- epsilon = 0.02-0.04 × perimeter



\---



\#### \*\*Day 7 (4/16): 템플릿 매칭 \& 특징\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- 템플릿 매칭 (matchTemplate)

\- NMS (Non-Maximum Suppression)

\- 코너 검출 (Harris, Shi-Tomasi)

\- 특징점 (SIFT, ORB)

\- 특징 매칭 (BFMatcher)

\- 호모그래피 (findHomography)



\*\*마스터한 함수:\*\*

```python

cv2.matchTemplate(), cv2.minMaxLoc()

cv2.cornerHarris(), cv2.goodFeaturesToTrack()

cv2.SIFT\_create(), cv2.ORB\_create()

cv2.BFMatcher(), cv2.findHomography()

```



\*\*핵심 개념:\*\*

\- TM\_CCOEFF\_NORMED (최고)

\- NMS: IoU 기반 중복 제거

\- SIFT: 정확도, ORB: 속도

\- Lowe's ratio test: 0.75

\- RANSAC: 아웃라이어 제거



\---



\#### \*\*Day 8 (4/17): 복습 \& 포트폴리오 시작\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- Week 2 핵심 복습

\- 치트시트 작성

\- 실습 문제 5개 풀이

\- Document Scanner 기획

\- 핵심 모듈 3개 구현 (detector, transformer, enhancer)



\*\*성과:\*\*

\- Week 2 완벽 정리

\- 포트폴리오 프로젝트 시작

\- GitHub 레포 생성



\---



\#### \*\*Day 9 (4/18): 포트폴리오 기능 확장\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- 텍스트 영역 검출 (analyzer.py)

\- 객체 검출 (object\_detector.py)

\- 배치 처리

\- CLI 인터페이스

\- 완전한 문서화



\*\*성과:\*\*

\- 7가지 핵심 기능 구현

\- README 완성

\- 실전 활용 가능



\---



\#### \*\*Day 10 (4/19): Week 2 마무리\*\*

\*\*학습 시간:\*\* 4시간  

\*\*핵심 내용:\*\*

\- Week 2 전체 회고

\- 성과 측정

\- 강점/약점 분석

\- Week 3 계획



\*\*성과:\*\*

\- Week 2 100% 완료

\- 포트폴리오 80% 완성



\---



\### Week 3 (Day 11-15)



\#### \*\*Day 11 (4/20): Tkinter GUI\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- Tkinter 기초 (위젯, 레이아웃, 이벤트)

\- 파일 다이얼로그

\- 이미지 표시 (PIL/Pillow)

\- Document Scanner GUI 구현

\- 단축키



\*\*마스터한 기술:\*\*

```python

tk.Tk(), tk.Label(), tk.Button(), tk.Entry()

tk.Frame(), tk.Checkbutton(), ttk.Progressbar()

filedialog.askopenfilename(), messagebox.showinfo()

ImageTk.PhotoImage()

root.bind('<Control-o>', callback)

```



\*\*성과:\*\*

\- 사용자 친화적 GUI

\- CLI + GUI 모두 지원



\---



\#### \*\*Day 12 (4/21): Tesseract OCR\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- Tesseract 설치 및 설정

\- pytesseract 사용법

\- 한글/영문 인식

\- OCR 전처리 기법

\- 신뢰도 측정

\- TXT/JSON 저장



\*\*마스터한 기술:\*\*

```python

pytesseract.image\_to\_string(img, lang='kor+eng')

pytesseract.image\_to\_data(img, output\_type=Output.DICT)

\# 전처리: 이진화, 노이즈 제거, 기울기 보정

```



\*\*성과:\*\*

\- 한글 OCR 지원

\- 구조화된 데이터 추출



\---



\#### \*\*Day 13 (4/22): PDF 출력 \& 성능 최적화\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- fpdf2 라이브러리

\- 이미지 PDF, 텍스트 PDF, 혼합 PDF

\- 다중 페이지

\- 성능 벤치마크

\- 메모리 최적화



\*\*마스터한 기술:\*\*

```python

from fpdf import FPDF

pdf = FPDF()

pdf.add\_page()

pdf.image(path, x, y, w)

pdf.multi\_cell(0, 10, text)

pdf.output('output.pdf')

```



\*\*성과:\*\*

\- 3가지 PDF 출력

\- 처리 속도 2-3초/문서

\- 포트폴리오 1호 완성!



\---



\#### \*\*Day 14 (4/23): 비디오 처리\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- VideoCapture 기초

\- 실시간 필터 (6종)

\- 색상 추적

\- 실시간 문서 스캐너

\- 안정화 시스템

\- 배경 제거 (MOG2)

\- 광학 흐름 (Lucas-Kanade)



\*\*마스터한 기술:\*\*

```python

cap = cv2.VideoCapture(0)

ret, frame = cap.read()

cv2.VideoWriter()

cv2.createBackgroundSubtractorMOG2()

cv2.calcOpticalFlowPyrLK()

```



\*\*성과:\*\*

\- 실시간 처리 마스터

\- 웹캠 문서 스캐너



\---



\#### \*\*Day 15 (4/24): 이미지 스티칭 \& 파노라마\*\*

\*\*학습 시간:\*\* 5시간  

\*\*핵심 내용:\*\*

\- 특징 매칭 심화 (SIFT vs ORB)

\- Lowe's ratio test

\- RANSAC 호모그래피

\- OpenCV Stitcher

\- 수동 스티칭 구현

\- 다중 이미지 파노라마

\- 자동 크롭

\- 실시간 파노라마 캡처



\*\*마스터한 기술:\*\*

```python

cv2.SIFT\_create(), cv2.ORB\_create()

bf.knnMatch(des1, des2, k=2)

cv2.findHomography(src, dst, cv2.RANSAC, 5.0)

cv2.Stitcher\_create()

stitcher.stitch(images)

```



\*\*성과:\*\*

\- 파노라마 생성 완벽 마스터

\- OpenCV 고급 기능 정복



\---



\## 🎯 OpenCV 함수 마스터 리스트 (80+)



\### \*\*이미지 I/O (5개)\*\*

```python

cv2.imread(), cv2.imwrite(), cv2.imshow()

cv2.waitKey(), cv2.destroyAllWindows()

```



\### \*\*색상 변환 (5개)\*\*

```python

cv2.cvtColor()

cv2.split(), cv2.merge()

cv2.inRange()

```



\### \*\*이미지 조작 (10개)\*\*

```python

cv2.resize()

cv2.getRotationMatrix2D(), cv2.warpAffine()

cv2.flip()

cv2.rectangle(), cv2.circle(), cv2.line(), cv2.polylines()

cv2.putText()

cv2.fillPoly()

```



\### \*\*필터링 (15개)\*\*

```python

cv2.GaussianBlur(), cv2.medianBlur(), cv2.bilateralFilter()

cv2.blur()

cv2.Canny(), cv2.Sobel(), cv2.Laplacian()

cv2.Scharr()

cv2.equalizeHist(), cv2.createCLAHE()

cv2.threshold(), cv2.adaptiveThreshold()

cv2.fastNlMeansDenoising()

```



\### \*\*모폴로지 (5개)\*\*

```python

cv2.getStructuringElement()

cv2.erode(), cv2.dilate()

cv2.morphologyEx()

```



\### \*\*기하학적 변환 (6개)\*\*

```python

cv2.getAffineTransform(), cv2.warpAffine()

cv2.getPerspectiveTransform(), cv2.warpPerspective()

cv2.remap()

cv2.resize()

```



\### \*\*윤곽선 (12개)\*\*

```python

cv2.findContours(), cv2.drawContours()

cv2.approxPolyDP()

cv2.arcLength(), cv2.contourArea()

cv2.boundingRect(), cv2.minAreaRect()

cv2.minEnclosingCircle(), cv2.fitEllipse()

cv2.convexHull(), cv2.isContourConvex()

cv2.moments()

```



\### \*\*특징 검출 \& 매칭 (10개)\*\*

```python

cv2.matchTemplate(), cv2.minMaxLoc()

cv2.cornerHarris(), cv2.goodFeaturesToTrack()

cv2.SIFT\_create(), cv2.ORB\_create()

cv2.BFMatcher(), cv2.FlannBasedMatcher()

cv2.findHomography()

cv2.perspectiveTransform()

```



\### \*\*도형 검출 (3개)\*\*

```python

cv2.HoughLines(), cv2.HoughLinesP()

cv2.HoughCircles()

```



\### \*\*비디오 처리 (7개)\*\*

```python

cv2.VideoCapture()

cap.read(), cap.get(), cap.set()

cv2.VideoWriter()

cv2.createBackgroundSubtractorMOG2()

cv2.calcOpticalFlowPyrLK()

```



\### \*\*스티칭 \& 파노라마 (2개)\*\*

```python

cv2.Stitcher\_create()

stitcher.stitch()

```



\*\*총 80+ 함수 마스터!\*\*



\---



\## 💡 핵심 개념 정리



\### \*\*1. 이미지 기초\*\*

\- 이미지 = NumPy 배열 (H×W×C)

\- BGR 순서 (OpenCV)

\- RGB 순서 (PIL, Matplotlib)

\- 좌표계: 좌상단 (0, 0)



\### \*\*2. 색상 공간\*\*

\- \*\*BGR\*\*: Blue-Green-Red

\- \*\*RGB\*\*: Red-Green-Blue

\- \*\*Grayscale\*\*: 단일 채널

\- \*\*HSV\*\*: Hue(색상), Saturation(채도), Value(명도)

&#x20; - H: 0-179, S: 0-255, V: 0-255

&#x20; - 색상 검출에 최적



\### \*\*3. 필터링\*\*

\- \*\*블러\*\*: 노이즈 제거

&#x20; - Gaussian: 일반적

&#x20; - Median: Salt \& Pepper 노이즈

&#x20; - Bilateral: 엣지 보존

\- \*\*엣지\*\*: 경계 검출

&#x20; - Canny: 최고 품질

&#x20; - Sobel: 방향성

&#x20; - Laplacian: 2차 미분

\- \*\*히스토그램\*\*:

&#x20; - equalizeHist: 전역

&#x20; - CLAHE: 지역 (더 자연스러움)



\### \*\*4. 모폴로지\*\*

\- \*\*Erosion\*\*: 침식 (작게)

\- \*\*Dilation\*\*: 팽창 (크게)

\- \*\*Opening\*\*: Erosion → Dilation (노이즈 제거)

\- \*\*Closing\*\*: Dilation → Erosion (구멍 메우기)



\### \*\*5. 변환\*\*

\- \*\*Affine\*\*: 3점, 평행선 유지

\- \*\*Perspective\*\*: 4점, 원근 표현

\- 용도: 문서 정면화, 이미지 정렬



\### \*\*6. 윤곽선\*\*

\- \*\*검출\*\*: findContours

\- \*\*근사\*\*: approxPolyDP

\- \*\*특성\*\*: 면적, 둘레, 중심

\- \*\*바운딩\*\*: Rect, RotatedRect, Circle, Ellipse



\### \*\*7. 특징 매칭\*\*

\- \*\*SIFT\*\*: 정확도 ⭐⭐⭐⭐⭐, 속도 ⭐⭐⭐

\- \*\*ORB\*\*: 정확도 ⭐⭐⭐⭐, 속도 ⭐⭐⭐⭐⭐

\- \*\*Lowe's ratio test\*\*: 0.75

\- \*\*RANSAC\*\*: 아웃라이어 제거



\### \*\*8. 호모그래피\*\*

\- 3×3 변환 행렬

\- 평면 간 변환

\- 용도: 문서, 파노라마, AR



\### \*\*9. 실시간 처리\*\*

\- VideoCapture(0) = 웹캠

\- ret, frame = cap.read()

\- waitKey(1) = 1ms 대기

\- 프레임별 OpenCV 적용



\### \*\*10. 이미지 스티칭\*\*

\- 특징 검출 → 매칭 → 호모그래피 → 워핑 → 블렌딩

\- 중복 영역: 30-50%

\- 카메라 회전만 (이동 최소)



\---



\## 📊 프로젝트 성과 분석



\### \*\*Document Scanner 통계\*\*

개발 기간:    6일 (Day 8-13)
코드 라인:    ~9,500
Python 파일:  15개
모듈:         9개
기능:         9가지
커밋:         35+

### **9가지 핵심 기능**
1. ✅ 자동 문서 스캔 (Canny + Perspective)
2. ✅ 문서 향상 (CLAHE + 노이즈 제거)
3. ✅ 텍스트 영역 검출 (윤곽선)
4. ✅ 객체 검출 (도장/서명/체크박스)
5. ✅ 배치 처리 (다중 문서)
6. ✅ Tkinter GUI (사용자 친화적)
7. ✅ OCR 텍스트 추출 (한글/영문)
8. ✅ 결과 저장 (JPG/PNG/TXT/JSON)
9. ✅ PDF 출력 (이미지/텍스트/혼합)

### **기술 스택**
- Python 3.11
- OpenCV 4.9
- NumPy 1.26
- Tkinter
- PIL/Pillow
- Tesseract OCR
- pytesseract
- fpdf2
- psutil

### **성능**
- 처리 속도: 2-3초/문서
- 메모리: ~100-300MB
- FPS: ~20-30 (실시간)

---

## 🎓 학습 방법 평가

### **효과적이었던 것**
1. **체계적 계획**
   - 매일 명확한 목표
   - 단계적 난이도
   - 시간 분배 적절

2. **실습 중심**
   - 이론 → 코드 → 테스트
   - 다양한 예제
   - 실전 프로젝트

3. **복습 충실**
   - Day 8 치트시트
   - Day 10 회고
   - 일일 정리

4. **문서화**
   - README 작성
   - 코드 주석
   - 학습 노트

5. **Git 활용**
   - 매일 커밋
   - 명확한 메시지
   - branch 전략

### **개선할 점**
1. **이론 깊이**
   - 알고리즘 원리
   - 수학적 배경
   - 논문 읽기

2. **실전 데이터**
   - 실제 이미지 부족
   - 엣지 케이스 미흡
   - 대용량 처리

3. **테스트 코드**
   - 단위 테스트
   - 통합 테스트
   - 자동화

4. **성능 최적화**
   - 병렬 처리
   - 메모리 관리
   - 프로파일링

---

이 문서가 완성되었습니다!