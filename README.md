\## 📂 파일 목록



\- `hello.py`: 인사 함수

\- `calculator.py`: 기본 계산기 함수 (add, subtract, multiply, divide)



\## 📅 개발 기록



\### 2026.04.11

\- calculator.py 추가

\- 사칙연산 함수 구현

## 📂 프로젝트 목록

### 1. hello.py
- 간단한 인사 함수

### 2. calculator.py
- 기본 사칙연산 함수 (add, subtract, multiply, divide)

### 3. student.py
- 학생 정보 관리 클래스
- 성적 관리 및 평균 계산

### 4. safe_calculator.py
- 예외 처리가 적용된 안전한 계산기
- ZeroDivisionError, ValueError, OverflowError 처리

### 5. log_manager.py
- 로그 파일 관리 시스템
- 로그 작성, 읽기, 검색, CSV 내보내기

### 6. file_organizer.py ⭐
- **파일 자동 정리 프로그램**
- 확장자별 파일 분류 및 이동
- 작업 히스토리 및 실행 취소 기능
- 사용법:
```bash
  python file_organizer.py preview   # 미리보기
  python file_organizer.py run       # 실행
  python file_organizer.py undo      # 취소
  python file_organizer.py history   # 히스토리
```

## 📅 개발 기록

### 2026.04.13 (Week 1 완료!)
- student.py: 클래스 & 객체지향 학습
- safe_calculator.py: 예외 처리 학습
- log_manager.py: 파일 I/O 학습
- file_organizer.py: 실무 유틸리티 제작

## 📂 Week 2 프로젝트 (OpenCV)

### 7. opencv_basics.py
- OpenCV 기본 개념 학습
- 이미지 = 배열 개념
- BGR vs RGB
- 픽셀 좌표계

### 8. image_loader.py
- 이미지 로드 및 속성 확인
- 다양한 형식 저장
- 샘플 이미지 생성

### 9. color_converter.py
- 색상 공간 변환 (BGR, RGB, Grayscale, HSV)
- 채널 분리
- HSV 색상 휠 생성

### 10. image_processor.py
- 이미지 크기 조정 (절대/비율/종횡비 유지)
- 이미지 자르기
- 회전 및 뒤집기
- 썸네일 생성
- 보간 방법 비교

### 11. image_editor.py
- 픽셀 조작
- 도형 그리기 (선, 사각형, 원)
- 텍스트 추가
- 워터마크
- 그라데이션

### 12. image_viewer.py ⭐
- **명령행 이미지 뷰어**
- 대화형 인터페이스
- 실시간 이미지 처리
- 사용법:
```bash
  python image_viewer.py [이미지파일]
  
  # 명령어
  info         - 정보
  gray         - 흑백 변환
  resize W H   - 크기 조정
  rotate A     - 회전
  save [PATH]  - 저장
  quit         - 종료
```

## 📅 개발 기록

### 2026.04.14 (Week 2 Day 5)
- OpenCV 기초 완전 정복
- 이미지 읽기/쓰기/변환
- 색상 공간 변환
- 크기 조정 및 회전
- 픽셀 조작 및 그리기
- 명령행 이미지 뷰어 완성


## 📂 Week 2 Day 6 프로젝트 (필터링)

### 13. color_detector.py
- HSV 색상 범위 기반 객체 검출
- 9가지 주요 색상 검출
- 색상 팔레트 생성
- HSV 색상 선택 도구

### 14. blur_filters.py
- Gaussian, Median, Bilateral, Average Blur
- 노이즈 추가 및 제거
- 블러 품질 측정
- 보간 방법 비교

### 15. edge_detector.py
- Sobel, Laplacian, Canny 엣지 검출
- 샤프닝 및 Unsharp Mask
- Auto Canny (자동 임계값)
- 엣지 오버레이

### 16. histogram_analyzer.py
- 히스토그램 계산 및 시각화
- 히스토그램 평활화
- CLAHE
- 밝기 분석

### 17. morphology_ops.py
- Erosion, Dilation
- Opening, Closing
- Morphological Gradient
- 노이즈 제거

### 18. filter_app.py ⭐⭐
- **종합 이미지 필터 애플리케이션**
- 10+ 필터 지원
- 필터 체인 (연속 적용)
- 히스토리 & 되돌리기
- 원본 비교 기능
- 사용법:
```bash
  python filter_app.py [이미지파일]
  
  # 명령어 예시
  blur gaussian 7
  sharpen 1.5
  edge canny 50 150
  clahe 3.0
  compare
  save result.jpg
```

## 📂 Week 2 Day 6 프로젝트 (기하학적 변환 & 윤곽선)

### 19. affine_transform.py
- Affine 변환 (이동, 회전, 크기, 전단, 반사)
- 3점 기반 변환
- 조합 변환

### 20. perspective_transform.py
- Perspective 변환 (4점 기반)
- 자동 크기 계산
- 조감도 (Bird's Eye View)
- 점 정렬 알고리즘

### 21. contour_detector.py
- 윤곽선 검출 (Threshold, Canny 기반)
- 윤곽선 그리기
- 윤곽선 속성 (면적, 둘레, 중심)
- 윤곽선 근사 (approxPolyDP)
- 검색 모드 비교

### 22. contour_features.py
- 바운딩 박스 (일반/회전)
- 최소 외접원/타원
- 볼록 껍질
- 모멘트
- Extent, Solidity

### 23. shape_classifier.py
- 도형 분류 (삼각형, 사각형, 오각형, 육각형, 원)
- 꼭짓점 개수 기반 분류
- Circularity 계산
- 도형별 통계

### 24. document_scanner.py ⭐
- **문서 스캐너**
- 문서 경계 자동 검출
- Perspective 변환으로 정면화
- 문서 향상 (CLAHE)
- 전후 비교

### 25. shape_detector_app.py ⭐
- **종합 도형 검출 애플리케이션**
- 자동 도형 검출 및 분류
- 특징 분석 및 표시
- 통계 출력

## 📅 개발 기록

### 2026.04.15 (Week 2 Day 6)
- Affine 변환 (이동, 회전, 크기, 전단, 반사)
- Perspective 변환 (원근)
- 윤곽선 검출 (findContours)
- 윤곽선 특징 (바운딩, 모멘트)
- 도형 인식 및 분류
- 문서 스캐너 완성
- 도형 검출기 완성

## 📂 Week 2 Day 7 프로젝트 (템플릿 매칭 & 특징 검출)

### 26. template_matcher.py
- 템플릿 매칭 기초
- 6가지 매칭 방법
- 결과 맵 시각화

### 27. multi_template_matcher.py
- 다중 객체 검출
- NMS (Non-Maximum Suppression)
- 다중 스케일 매칭

### 28. corner_detector.py
- Harris Corner
- Shi-Tomasi Corner
- 서브픽셀 정확도

### 29. feature_detector.py
- SIFT 특징점
- ORB 특징점
- 키포인트 시각화

### 30. feature_matcher.py
- Brute-Force 매칭
- Lowe's ratio test
- 호모그래피 추정

### 31. object_finder_app.py ⭐
- 객체 찾기 애플리케이션
- 템플릿 기반 검색
- NMS 적용

### 32. image_matcher_app.py ⭐
- 이미지 매칭 애플리케이션
- 특징점 매칭
- 객체 인식

## 📅 개발 기록

### 2026.04.16 (Week 2 Day 7)
- 템플릿 매칭
- 다중 객체 검출 & NMS
- 코너 검출
- SIFT/ORB 특징점
- 특징 매칭
- 객체 찾기 앱
- 이미지 매칭 앱


## 🎥 비디오 처리 (Day 14)

### VideoCapture 기초
- 웹캠 입력
- 비디오 파일 재생
- 비디오 녹화
- FPS 제어
- 키보드 입력

### 실시간 처리
- 실시간 필터 (6종)
- 색상 추적
- 모션 감지

### 실시간 문서 스캔
- 웹캠 문서 검출
- 자동 캡처
- 다중 페이지
- 안정화

### 고급 기능
- 배경 제거 (MOG2)
- 광학 흐름 (Lucas-Kanade)

### 예제 파일
- `video_basics.py` - VideoCapture 기초
- `realtime_filters.py` - 실시간 필터
- `realtime_scanner.py` - 실시간 문서 스캐너
- `advanced_video.py` - 고급 비디오 기능

## 🌄 이미지 스티칭 & 파노라마 (Day 15)

### 특징 매칭 심화
- SIFT vs ORB 비교
- Lowe's ratio test
- RANSAC 호모그래피
- 인라이어/아웃라이어

### 이미지 스티칭
- OpenCV Stitcher 클래스
- 수동 스티칭 구현
- 2개 이미지 결합
- 호모그래피 변환

### 파노라마 생성
- 다중 이미지 스티칭
- 순차 결합
- 자동 크롭
- 블렌딩

### 실시간 파노라마
- 웹캠 캡처
- 다중 프레임
- 실시간 스티칭

### 예제 파일
- `feature_matching_advanced.py` - 특징 매칭 심화
- `stitching_basics.py` - 스티칭 기초
- `panorama_generator.py` - 파노라마 생성기
- `realtime_panorama.py` - 실시간 파노라마
