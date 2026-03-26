from django.urls import path

from measurement.views import SensorView, SensorItemView, MeasurementView, MeasurementItemView

urlpatterns = [
    # TODO: зарегистрируйте необходимые маршруты
    path('sensors/', SensorView.as_view()),
    path('sensors/<pk>/', SensorItemView.as_view()),
    path('measurements/', MeasurementView.as_view()),
    path('measurements/<pk>/', MeasurementItemView.as_view()),
]
