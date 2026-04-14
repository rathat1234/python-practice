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

## 📅 개발 기록

### 2026.04.15 (Week 2 Day 6)
- 색상 기반 객체 검출 (HSV)
- 블러링 필터 (Gaussian, Median, Bilateral)
- 엣지 검출 (Sobel, Canny)
- 히스토그램 평활화 & CLAHE
- 모폴로지 연산
- 종합 필터 앱 완성

