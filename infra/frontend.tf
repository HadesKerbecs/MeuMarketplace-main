resource "aws_s3_bucket_object" "frontend_html" {
  bucket       = aws_s3_bucket.b.bucket
  key          = "index.html"
  source       = "../frontend/index.html"
  acl          = "public-read"
  content_type = "text/html"
  source_hash  = filemd5("../frontend/index.html")
}

resource "aws_s3_bucket_object" "frontend_css" {
  bucket       = aws_s3_bucket.b.bucket
  key          = "style.css"
  source       = "../frontend/style.css"
  acl          = "public-read"
  content_type = "text/css"
  source_hash  = filemd5("../frontend/style.css")
}

resource "aws_s3_bucket_object" "frontend_js" {
  bucket       = aws_s3_bucket.b.bucket
  key          = "scripts.js"
  source       = "../frontend/scripts.js"
  acl          = "public-read"
  content_type = "application/javascript"
  source_hash  = filemd5("../frontend/scripts.js")
}

resource "aws_s3_bucket_policy" "frontend_policy" {
  bucket = aws_s3_bucket.b.bucket

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid       = "PublicReadGetObject"
        Effect    = "Allow"
        Principal = "*"
        Action    = "s3:GetObject"
        Resource  = [
          "${aws_s3_bucket.b.arn}/*"
        ]
      },
    ]
  })
}
