
# =========================================================
# 1. GitHub OIDC Certificate
# =========================================================

data "tls_certificate" "github" {
  url = "https://token.actions.githubusercontent.com"
}


# =========================================================
# 2. GitHub OIDC Identity Provider
# =========================================================

resource "aws_iam_openid_connect_provider" "github" {
  url = "https://token.actions.githubusercontent.com"

  client_id_list = [
    "sts.amazonaws.com"
  ]

  thumbprint_list = [
    data.tls_certificate.github.certificates[0].sha1_fingerprint
  ]
}


# =========================================================
# 3. IAM Role for GitHub Actions
# =========================================================

resource "aws_iam_role" "github_actions" {
  name = "sentinelml-github-actions-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Principal = {
          Federated = aws_iam_openid_connect_provider.github.arn
        }

        Action = "sts:AssumeRoleWithWebIdentity"

        Condition = {
          StringEquals = {
            "token.actions.githubusercontent.com:aud" = "sts.amazonaws.com"
          }

          StringLike = {
            "token.actions.githubusercontent.com:sub" = "repo:${var.github_owner}/${var.github_repo}:ref:refs/heads/main"
          }
        }
      }
    ]
  })
}


# =========================================================
# 4. IAM Policy: S3 Read-Only Access for DVC
# =========================================================

resource "aws_iam_role_policy" "github_actions_s3_read" {
  name = "sentinelml-dvc-s3-read"
  role = aws_iam_role.github_actions.id

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [

      # List objects only under the DVC prefix
      {
        Effect = "Allow"

        Action = [
          "s3:ListBucket"
        ]

        Resource = "arn:aws:s3:::${var.dvc_bucket_name}"

        Condition = {
          StringLike = {
            "s3:prefix" = [
              "dvcstore",
              "dvcstore/*"
            ]
          }
        }
      },

      # Get bucket location
      {
        Effect = "Allow"

        Action = [
          "s3:GetBucketLocation"
        ]

        Resource = "arn:aws:s3:::${var.dvc_bucket_name}"
      },

      # Download DVC objects
      {
        Effect = "Allow"

        Action = [
          "s3:GetObject"
        ]

        Resource = "arn:aws:s3:::${var.dvc_bucket_name}/dvcstore/*"
      }
    ]
  })
}

