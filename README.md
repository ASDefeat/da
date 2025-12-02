# Mini Project: Gesture Recognizer (paper / rock / scissors)

이 레포지토리는 YOLOv8을 사용해 손 제스처(paper, rock, scissors)를 학습하고 데모를 실행하기 위한 코드와 설명을 담고 있습니다.

프로젝트 구성 요약
- `infer_webcam.py` : 로컬에서 웹캠 또는 비디오 파일로 모델을 실행하는 데모 스크립트
- `train_yolo.py` : Ultralytics YOLOv8 학습 래퍼 스크립트
- `convert_polygons_to_bboxes.py` : (필요 시) Roboflow polygon 라벨을 YOLO bbox로 변환하는 스크립트
- `datasets/` : train/valid 이미지 및 라벨 (주의: 대용량 파일은 GitHub LFS 또는 외부 호스팅 권장)
- `runs/` : 학습/추론 시 생성되는 결과 (로컬 실행 시 생성됨)

빠른 실행 (로컬)
1. 의존성 설치:
```powershell
python -m pip install -U pip
pip install -r requirements.txt
# 또는 최소: pip install -U ultralytics opencv-python
```
2. 웹캠/비디오 데모 실행:
```powershell
python infer_webcam.py --weights runs\detect\train2\weights\best.pt --source 0 --device 0
# 또는 비디오 파일로 테스트
python infer_webcam.py --weights C:\path\to\miniproj_best.pt --source C:\path\to\predict2_demo.mp4 --device cpu
```

GitHub 제출 & 배포 가이드 (교수님 제출용)
1) 리포지토리 생성
	 - GitHub 웹사이트에서 새 리포지토리 생성(또는 `gh` CLI 사용).
	 - 민감/대용량 파일(모델 가중치, dataset)은 기본 브랜치에 직접 올리지 마세요.

2) 코드만 GitHub에 올리기 (권장)
	 - 로컬에서 Git 초기화 및 첫 커밋:
```powershell
git init
git add .
git commit -m "Initial commit: YOLOv8 gesture recognizer"
# 원격 리포지토리 추가 (예: https://github.com/<username>/<repo>.git)
git remote add origin https://github.com/<username>/<repo>.git
git branch -M main
git push -u origin main
```

3) 모델 가중치 및 대용량 데이터 관리 옵션 (권장 순서)
- GitHub LFS 사용: 가중치(`*.pt`)는 LFS로 관리합니다.
	```powershell
	git lfs install
	git lfs track "*.pt"
	git add .gitattributes
	git add path/to/best.pt
	git commit -m "Add model weights via LFS"
	git push origin main
	```
- 대체(권장 더 쉬운 방법): Google Drive / Hugging Face Hub / Zenodo에 `best.pt`와 `predict2_demo.mp4` 업로드 후 README에 다운로드 링크를 기재하세요.
	- Hugging Face Hub: 모델 및 dataset을 업로드하면 `pip install huggingface_hub` 또는 `git lfs` 없이 배포 가능.

4) 제출용 README 체크리스트
- 프로젝트 목적과 사용 방법(명령어 포함)
- 데이터셋 출처와 개수(학습/검증 이미지 수)
- 모델 성능 요약 (mAP, precision, recall) — `runs/.../results.csv`의 요약값을 기입
- 시연 방법: 로컬 웹캠 또는 비디오 파일 재생(명령어)과 예상 동작
- 가중치 다운로드 링크 또는 LFS 사용 여부

문제 발생 시 유의사항
- 가중치(.pt) 파일을 GitHub에 직접 올릴 경우 리포지토리 용량 제한에 걸릴 수 있습니다. 반드시 LFS를 사용하거나 외부에 업로드하세요.
- 데이터셋은 개인 정보/저작권 문제가 없는지 확인하세요.

도움이 필요하면 제가 다음을 대신해 드립니다:
- `README.md`에 학습 결과(mAP 등)와 시연 스크립트를 자동으로 요약해 추가
- `.gitattributes`와 `.gitignore` 파일 생성 및 `git lfs` 추적 설정 안내
- GitHub 리포지토리 생성 후 로컬에서 원격에 푸시하는 명령어를 단계별로 실행하는 가이드

---
작업을 원하시면 어떤 걸 먼저 도와드릴까요? 예: (A) `.gitattributes`와 `.gitignore` 생성, (B) LFS 설정 예시 적용, (C) README에 성능수치 자동 추가

**Repository (제출용)**

이 프로젝트를 제출할 GitHub 저장소로 `https://github.com/ASDefeat/da` 를 사용하시면 됩니다.

아래 명령을 로컬 `c:\miniproj` 폴더에서 실행하면 현재 작업 내용을 원격 리포지토리로 업로드할 수 있습니다. (Windows PowerShell)

```powershell
# 1) 로컬에서 한 번만 실행: git 초기화(필요한 경우) 및 사용자 정보 설정
git init
git config user.name "Your Name"
git config user.email "you@example.com"

# 2) Git LFS 설치 및 설정 (모델 가중치 추적)
git lfs install
git lfs track "*.pt"
git add .gitattributes

# 3) 변경사항 스테이지 및 커밋
git add .
git commit -m "Initial commit: YOLOv8 gesture recognizer"

# 4) 원격 추가 및 푸시 (원격이 비어있을 때)
git remote add origin https://github.com/ASDefeat/da.git
git branch -M main
git push -u origin main
```

만약 원격에 이미 다른 커밋이 있고 충돌이 발생하면 `git pull --rebase origin main`로 동기화한 뒤 다시 푸시하세요.

가중치(.pt)는 크기가 커서 GitHub에 직접 올리기보다 다음 중 하나를 권장합니다:
- Git LFS로 올리기 (위 명령으로 추적 설정 후 `git add path/to/best.pt` → commit → push)
- Google Drive 또는 Hugging Face Hub에 업로드 후 README에 다운로드 링크 추가 (간편)

- (1) 로컬에서 실행할 완전한 PowerShell 스크립트(`push_to_github.ps1`)를 제공했으므로, 해당 스크립트를 실행하면 필요한 단계를 자동으로 진행합니다.
- (2) `best.pt`를 Drive/Hugging Face에 업로드하는 Colab 셀을 노트북에 추가해 드리겠습니다.
- (3) 업로드한 가중치의 공개 다운로드 링크를 `README.md`에 자동으로 삽입해 드립니다.
 
**Contact / 제출자 정보**
- Name: andy lee
- Email: andy09091919@gmail.com

- (1) 로컬에서 실행할 완전한 PowerShell 스크립트(`push_to_github.ps1`)를 제공했으므로, 해당 스크립트를 실행하면 필요한 단계를 자동으로 진행합니다.
- (2) `best.pt`를 Drive/Hugging Face에 업로드하는 Colab 셀을 노트북에 추가해 드리겠습니다.
- (3) 업로드한 가중치의 공개 다운로드 링크를 `README.md`에 자동으로 삽입해 드립니다.


# 나만의 커스텀 제스처 인식기 (YOLOv8 Fine-tuning)

## 개요
- 목적: 직접 촬영한 데이터로 손동작(예: `V_Sign` vs `Fist`)을 인식하는 YOLOv8 기반 객체검출 모델을 전이학습으로 구현하고, 하이퍼파라미터 튜닝 후 웹캠 데모를 수행합니다.
 - 목적: 직접 촬영한 데이터로 손동작(예: `scissors` vs `rock` vs `paper`)을 인식하는 YOLOv8 기반 객체검출 모델을 전이학습으로 구현하고, 하이퍼파라미터 튜닝 후 웹캠 데모를 수행합니다.

## 빠른 시작
1. Python 환경(권장: 3.10+) 준비
2. 의존성 설치:
```powershell
pip install -r requirements.txt
```

3. 데이터 준비: Roboflow 등에서 `data.yaml` 형식으로 준비(또는 Colab에서 업로드)
4. 학습 예시:
```powershell
python train_yolo.py --data data.yaml --model yolov8n.pt --epochs 50 --imgsz 640 --lr 0.01 --batch 16
```
5. 웹캠 추론 예시:
```powershell
python infer_webcam.py --weights runs/train/exp/weights/best.pt --conf 0.6
```

## 파일 설명
- `train_yolo.py`: Ultralytics YOLOv8을 이용한 fine-tuning 스크립트
- `infer_webcam.py`: 학습된 가중치로 실시간 웹캠 추론 스크립트
- `requirements.txt`: 필요한 패키지 목록
- `colab_yolov8_finetune.ipynb`: Colab용 실행 노트북 템플릿

## 데이터 수집 가이드 (요약)
- 웹캠/폰으로 직접 촬영 (인터넷 다운로드 금지)
- **클래스**: `V_Sign` (브이) / `Fist` (주먹) / `Bojagi` (보자기 스타일 손동작) — 3클래스 권장
- **수량 권장**: 클래스당 30~50장 권장(총 90~150장 권장). 클래스가 늘어나면 각 클래스의 최소 샘플을 확보하세요.
- **클래스**: `scissors` (가위) / `rock` (주먹) / `paper` (보자기/손바닥) — 3클래스 권장
- **수량 권장**: 클래스당 30~50장 권장(총 90~150장 권장). 클래스가 늘어나면 각 클래스별로 최소 샘플을 확보하세요.
- Roboflow로 바운딩박스 라벨링 후 YOLO 형식(`data.yaml`)으로 export
- Roboflow의 Augmentation(회전, 밝기, 노이즈 등)을 활용하여 데이터 부족을 보완

## 튜닝 팁
- `epochs`: 10 -> 50 -> 100 순으로 실험
- `lr0`(learning rate): 너무 크면 발산, 작으면 느린 수렴
- `batch`: GPU 메모리에 따라 조정
- `conf`(추론): FP/FN 균형 맞추기 위해 실험

## 데모 준비
- `best.pt` 준비 후 노트북으로 웹캠 실행
- 발표용 스크린샷: 라벨링, `results.png`, 데모 영상 포함

문의: 추가로 Colab 노트북 내용을 확장하거나 발표용 PPT 슬라이드를 만들어드릴게요.