from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from shop import views 
from django.contrib.auth import views as auth_views

urlpatterns = [
    # 1. Admin Panel
    path('admin/', admin.site.urls),

    # 2. Main Gallery & Cart Logic
    path('', views.home, name='home'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.view_cart, name='view_cart'),

    # 3. Expert Sessions
    path('book-session/', views.book_session, name='book_session'),

    # 4. Authentication (Login, Register, Logout)
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'), # The new Registration page
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

] 

# 5. Serving Static and Media files (Images & CSS)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)