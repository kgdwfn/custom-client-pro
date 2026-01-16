from django.db import models
import uuid

class GithubRun(models.Model):
    uuid = models.CharField(max_length=100, unique=True, verbose_name="构建唯一标识")
    status = models.CharField(max_length=100, default="pending", verbose_name="构建状态")
    filename = models.CharField(max_length=255, default="rustdesk", verbose_name="客户端文件名")
    direction = models.CharField(max_length=100, default="both", verbose_name="连接方向")
    progress_message = models.TextField(blank=True, verbose_name="进度信息")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        db_table = "github_runs"
        verbose_name = "GitHub 构建记录"
        verbose_name_plural = "GitHub 构建记录"

    def __str__(self):
        return f"{self.uuid} ({self.status})"
