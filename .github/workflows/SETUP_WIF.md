# GitHub Actions → Cloud Run 自動デプロイ 初期設定 (Workload Identity Federation)

以下を **Google Cloud Shell** (https://shell.cloud.google.com) で1回だけ実行してください。
ローカルの gcloud は SSL 証明書エラーが出ていたため、Cloud Shell の利用を推奨します。

```bash
PROJECT_ID=wa3bon
REPO_FULL="WA3BON/portfolio"   # GitHub の owner/repo

PROJECT_NUMBER=$(gcloud projects describe $PROJECT_ID --format='value(projectNumber)')

# 1. デプロイ専用のサービスアカウントを作成
gcloud iam service-accounts create github-actions-deployer \
  --project=$PROJECT_ID \
  --display-name="GitHub Actions Deployer"

SA_EMAIL="github-actions-deployer@${PROJECT_ID}.iam.gserviceaccount.com"

# 2. 必要な権限を付与 (Cloud Run デプロイ + Artifact Registry push)
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:${SA_EMAIL}" \
  --role="roles/run.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:${SA_EMAIL}" \
  --role="roles/artifactregistry.writer"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:${SA_EMAIL}" \
  --role="roles/iam.serviceAccountUser"

# 3. Workload Identity Pool を作成
gcloud iam workload-identity-pools create "github-pool" \
  --project=$PROJECT_ID \
  --location="global" \
  --display-name="GitHub Actions Pool"

# 4. Provider を作成し、自分の repo からのみ利用可能に制限
gcloud iam workload-identity-pools providers create-oidc "github-provider" \
  --project=$PROJECT_ID \
  --location="global" \
  --workload-identity-pool="github-pool" \
  --display-name="GitHub provider" \
  --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository" \
  --attribute-condition="assertion.repository=='${REPO_FULL}'" \
  --issuer-uri="https://token.actions.githubusercontent.com"

# 5. この GitHub repo がサービスアカウントを利用(なりすまし)できるように許可
gcloud iam service-accounts add-iam-policy-binding "${SA_EMAIL}" \
  --project=$PROJECT_ID \
  --role="roles/iam.workloadIdentityUser" \
  --member="principalSet://iam.googleapis.com/projects/${PROJECT_NUMBER}/locations/global/workloadIdentityPools/github-pool/attribute.repository/${REPO_FULL}"

# 6. GitHub Secrets に登録する値を出力
echo "WIF_SERVICE_ACCOUNT = ${SA_EMAIL}"
echo "WIF_PROVIDER = projects/${PROJECT_NUMBER}/locations/global/workloadIdentityPools/github-pool/providers/github-provider"
```

## GitHub 側の設定

上記コマンドの最後に出力される2つの値を、GitHub リポジトリの
`Settings → Secrets and variables → Actions → New repository secret` に登録:

| Secret名 | 値 |
|---|---|
| `WIF_PROVIDER` | `projects/<PROJECT_NUMBER>/locations/global/workloadIdentityPools/github-pool/providers/github-provider` |
| `WIF_SERVICE_ACCOUNT` | `github-actions-deployer@wa3bon.iam.gserviceaccount.com` |

## 動作確認

設定後、`main` ブランチに push すると `.github/workflows/deploy.yml` が自動実行され、
ビルド → Artifact Registry push → Cloud Run デプロイ まで自動化されます。
これで今後 `docker tag` / `docker push` を手動でやる必要はなくなります。

---

## Artifact Registry の自動クリーンアップ設定(ストレージ課金対策)

`git push` のたびに新しいイメージが増え続けるとストレージ課金が発生するため、
**最新5個だけ残して古いイメージを自動削除**するポリシーを設定します。

Cloud Shell で、このリポジトリを clone した状態(または `artifact-cleanup-policy.json` を
Cloud Shell にアップロードした状態)で以下を実行:

```bash
gcloud artifacts repositories set-cleanup-policies web \
  --project=wa3bon \
  --location=us-central1 \
  --policy=.github/workflows/artifact-cleanup-policy.json
```

設定内容の確認:

```bash
gcloud artifacts repositories describe web \
  --project=wa3bon \
  --location=us-central1
```

注意点:
- クリーンアップは即時ではなく、Google側で定期的(通常24時間以内)に実行されます。
- 現在デプロイ中のイメージ(Cloud Runが参照しているタグ)が「最新5個」に含まれていれば安全です。
- ポリシーは1回設定すれば継続的に有効なので、再実行は不要です。
