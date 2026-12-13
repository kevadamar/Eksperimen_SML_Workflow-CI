# Workflow-CI

Kriteria 3 kelas *Membangun Sistem Machine Learning* Dicoding. GitHub Actions melatih ulang model klasifikasi kondisi keuangan dari dataset yang sudah diproses, menyimpan artefak MLflow, dan menerbitkan image model ke Docker Hub.

## Struktur repo

```text
Workflow-CI
├── .github/workflows/ci.yml
├── MLProject
│   ├── MLproject
│   ├── conda.yaml
│   ├── modelling.py
│   └── namadataset_preprocessing/{train,test}.csv
├── mlruns/
└── DockerHub.txt
```

## Menjalankan training secara lokal

Gunakan Python 3.12.7. Jalankan perintah berikut dari root repo dengan virtual environment aktif. Perintah ini memakai dataset train/test yang sudah disertakan di `MLProject/namadataset_preprocessing/`.

```bash
python -m pip install mlflow==2.19.0 scikit-learn==1.10.0 pandas==2.3.3 numpy==2.5.5
mlflow run MLProject --env-manager=local
```

Training lokal bisa dijalankan tanpa kredensial Docker Hub. Dengan konfigurasi tracking bawaan, hasil run lokal masuk ke `mlruns/`. [Definisi MLflow Project](MLProject/MLproject) · [Versi dependensi](MLProject/conda.yaml)

Dengan parameter bawaan, MLflow Project mencatat `max_depth=0`, lalu skrip mengubahnya menjadi `None` untuk melatih pohon tanpa batas kedalaman. Uji lokal menampilkan peringatan konflik pencatatan parameter ini. Run tetap selesai dan menyimpan model serta confusion matrix. [Skrip training](MLProject/modelling.py)

## GitHub Actions

CI berjalan saat push ke `main` mengubah isi `MLProject/` atau file `.github/workflows/ci.yml`. Jalankan juga secara manual lewat **Actions → CI → Run workflow**.

1. Latih model dengan MLflow Project dan ambil ID run.
2. Unggah `mlruns/` ke GitHub Actions sebagai `mlruns-<run-id>` dan commit artefak pelatihan ke repo.
3. Bangun image dengan `mlflow models build-docker` dan push ke Docker Hub dengan tag `latest` serta tag ID run.

Tambahkan kedua secret berikut di **Settings → Secrets and variables → Actions** untuk tahap publikasi image. [Konfigurasi CI](.github/workflows/ci.yml)

| Secret | Nilai |
|---|---|
| `DOCKER_HUB_USERNAME` | Username Docker Hub |
| `DOCKER_HUB_ACCESS_TOKEN` | Access token Docker Hub dengan izin baca dan tulis |

## Bukti run CI

Run yang dirujuk di sini menghasilkan model, confusion matrix, kurva precision-recall, dan kurva ROC. [Run CI yang berhasil](https://github.com/kevadamar/Eksperimen_SML_Workflow-CI/actions/runs/48664980727) · [Folder artefak](mlruns/0/191be018ac2540ebbe55a1a38d280b0e/artifacts/) · [Image di Docker Hub](https://hub.docker.com/r/kevadamar/status-keuangan-tangerang)

![Confusion matrix data latih dari run CI](mlruns/0/191be018ac2540ebbe55a1a38d280b0e/artifacts/training_confusion_matrix.png)
