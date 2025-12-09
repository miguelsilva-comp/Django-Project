from django.contrib import admin

from .models import Council, Project, Bidder

class CouncilAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
    ('Name', {'fields': ('name','slug')}),
    (
        'Contacts', {'fields': ('contact','contact_email')}
    ),
    (
        'Population', {'fields': ('population',)}
    ),

    )

    list_display = ('name','contact','population','contact_email')
    search_fields = ['name']
    ordering = ('name','population')
    readonly_fields = ('created_at', 'updated_at')


class BidderInLine(admin.TabularInline):
        model = Bidder
        extra = 1

class ProjectAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'description')
        }),
        ('Financial', {
            'fields': ('budget',)
        }),
        ('Authority', {
            'fields': ('council',)
        }),
    )

    inlines = [BidderInLine]
    list_display = ('title','budget','council')
    list_filter = ('council',)
    search_fields = ('title','budget')
    ordering = ('-budget',)
    readonly_fields = ('created_at', 'updated_at')


class BidderAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Name', {
            'fields': ('bidder_name',)
        }),
        ('Contact', {
            'fields': ('bidder_email',)
        }),
        ('Project', {
            'fields': ('project',)
        }),
    )

    list_display = ('bidder_name','bidder_email','project')
    list_filter = ('project','project__council')
    search_fields = ('bidder_name','bidder_email')



admin.site.register(Council, CouncilAdmin)

admin.site.register(Project, ProjectAdmin)

admin.site.register(Bidder, BidderAdmin)

admin.site.site_header = "Supply Chain Admin"
admin.site.site_title ="Supply Chain"
admin.site.index_title ="Admin"







