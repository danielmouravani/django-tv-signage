# CODIGO COMPLETO

from django.contrib import admin
from .models import Playlist, MediaItem

# Esta classe permite que os Itens de Mídia sejam adicionados diretamente
# dentro da página de edição da Playlist, o que é muito mais intuitivo.
class MediaItemInline(admin.TabularInline):
    model = MediaItem
    extra = 1 # Mostra 1 campo extra para adicionar um novo item por padrão.

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('nome', 'usuario', 'slug')
    # Preenche o campo 'slug' automaticamente a partir do campo 'nome'
    prepopulated_fields = {'slug': ('nome',)}
    # Adiciona a interface para gerenciar MediaItem dentro da Playlist
    inlines = [MediaItemInline]

