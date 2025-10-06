# CODIGO COMPLETO

from django.db import models
from django.contrib.auth.models import User

class Playlist(models.Model):
    nome = models.CharField(max_length=100)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Usuário")
    slug = models.SlugField(
        unique=True,
        help_text="Link único para a exibição. Ex: 'tv-recepcao'. Use apenas letras, números, traços e underlines."
    )

    def __str__(self):
        return self.nome

class MediaItem(models.Model):
    TIPO_CHOICES = (
        ('imagem', 'Imagem'),
        ('video', 'Vídeo'),
    )
    playlist = models.ForeignKey(Playlist, related_name='itens', on_delete=models.CASCADE)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    arquivo = models.FileField(upload_to='media/', verbose_name="Arquivo (Imagem ou Vídeo)")
    duracao_imagem = models.PositiveIntegerField(
        default=10,
        verbose_name="Tempo de exibição (segundos)",
        help_text="Aplicável apenas para imagens. O vídeo usará sua própria duração."
    )
    ordem = models.PositiveIntegerField(
        default=0,
        help_text="Define a ordem de exibição na playlist."
    )

    class Meta:
        ordering = ['ordem']
        verbose_name = "Item de Mídia"
        verbose_name_plural = "Itens de Mídia"

    def __str__(self):
        # Retorna o nome do arquivo, que é mais útil que "Item 1", "Item 2", etc.
        return self.arquivo.name.split('/')[-1]