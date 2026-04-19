\# Week 2 학습 총정리



\## 📅 학습 기간

2026년 4월 13일 \~ 4월 19일 (7일)



\## 🎯 학습 목표

OpenCV 기초부터 실전 프로젝트까지



\## 📚 학습 내용



\### 1주차 (Day 4-5): 기초

\- Git 복습

\- OpenCV 설치 및 기초

\- 이미지 I/O, 색상 변환

\- 이미지 처리 (resize, rotate, flip)

\- 도형 그리기, 텍스트



\### 2주차 (Day 6): 중급

\- 필터링 (블러, 엣지, 히스토그램, 모폴로지)

\- 기하학적 변환 (Affine, Perspective)

\- 윤곽선 검출 및 분석

\- 도형 인식



\### 3주차 (Day 7): 고급

\- 템플릿 매칭, NMS

\- 코너 검출

\- 특징점 (SIFT, ORB)

\- 특징 매칭, 호모그래피



\### 4주차 (Day 8-9): 프로젝트

\- Week 2 복습

\- 포트폴리오 기획

\- Document Scanner 구현

\- 텍스트 분석, 객체 검출

\- 완전한 문서화



\## 🏆 주요 성과



\### 포트폴리오 1호: Document Scanner

\*\*기능:\*\*

1\. 자동 문서 스캔

2\. 문서 향상

3\. 텍스트 영역 검출

4\. 객체 검출

5\. 배치 처리



\*\*기술:\*\*

\- Perspective 변환

\- CLAHE

\- 적응형 이진화

\- 윤곽선 검출

\- Hough Circle



\### GitHub 레포

1\. learning-git

2\. python-practice (32개 파일)

3\. document-scanner (완성 프로젝트)



\## 📊 통계

\- 학습 시간: 46시간

\- 코드: 7300+ 라인

\- 커밋: 66+ 개

\- 이미지: 150+ 개



\## 💡 핵심 학습 내용



\### OpenCV 함수 마스터

```python

\# 필수

cv2.imread(), cv2.imwrite()

cv2.cvtColor()

cv2.resize()

cv2.Canny()

cv2.findContours()

cv2.getPerspectiveTransform()

cv2.warpPerspective()



\# 중요

cv2.GaussianBlur()

cv2.adaptiveThreshold()

cv2.createCLAHE()

cv2.morphologyEx()

cv2.approxPolyDP()

cv2.HoughCircles()

```



\### 핵심 개념

1\. 이미지 = NumPy 배열

2\. BGR 순서 (OpenCV)

3\. HSV 색상 공간

4\. Perspective 변환 (4점)

5\. 윤곽선 기반 분석

6\. CLAHE 향상

7\. NMS 중복 제거



\## 🎓 배운 것



\### 기술적

\- OpenCV 핵심 기능

\- 이미지 처리 파이프라인

\- 프로젝트 구조 설계

\- Git 워크플로우



\### 비기술적

\- 체계적 학습 방법

\- 문서화 중요성

\- 포트폴리오 가치

\- 실전 경험



\## 📝 개선 필요

\- 심화 특징 매칭

\- 성능 최적화

\- 실제 데이터 처리

\- 이론 깊이



\## 🚀 다음 단계

\- Week 3: YOLO + 딥러닝

\- 포트폴리오 2호

\- 실전 데이터셋

