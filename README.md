# Workflow-CI

Kriteria 3 submission *Membangun Sistem Machine Learning* (Dicoding): re-training otomatis dengan MLflow Project + GitHub Actions.

```
Workflow-CI
├── .github/workflows/ci.yml
├── MLProject
│   ├── MLproject
│   ├── conda.yaml
│   ├── modelling.py
│   └── namadataset_preprocessing/{train,test}.csv
├── mlruns/                 # artefak hasil CI (di-commit oleh workflow)
└── DockerHub.txt
```

Workflow berjalan setiap ada push ke `main` yang mengubah `MLProject/`, atau manual lewat **Actions → CI → Run workflow**. Langkahnya:
melatih model (`mlflow run`), menyimpan `mlruns/` sebagai artefak Actions sekaligus commit ke repo ini, lalu `mlflow models build-docker` dan push image ke Docker Hub.

Secrets yang dibutuhkan (Settings → Secrets and variables → Actions):

| Nama | Isi |
|---|---|
| `DOCKER_HUB_USERNAME` | username Docker Hub |
| `DOCKER_HUB_ACCESS_TOKEN` | access token Docker Hub (Read & Write) |
