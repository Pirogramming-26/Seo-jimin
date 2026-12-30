from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=50, verbose_name='이름')

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('SF', 'SF'),
        ('Horror', 'Horror'),
        ('Romance', 'Romance'),
        ('Animation', 'Animation'),
    ]

    title = models.CharField(max_length=100, verbose_name='제목')
    release_year = models.IntegerField(verbose_name='개봉년도')
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField(max_length=200, verbose_name='주연')
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES,
        verbose_name='장르',
    )
    rating = models.FloatField(verbose_name='별점')
    running_time = models.PositiveIntegerField(verbose_name='러닝타임(분)')
    content = models.TextField(verbose_name='리뷰')

    def __str__(self):
        return self.title

    def running_time_display(self):
        hours = self.running_time // 60
        minutes = self.running_time % 60
        return f'{hours}시간 {minutes}분'