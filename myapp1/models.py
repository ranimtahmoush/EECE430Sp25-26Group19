
from django.db import models
# Model for volleyball player list with CRUD fields
class VoleyPlayerList(models.Model):
	POSITION_CHOICES = [
		('Setter', 'Setter'),
		('Outside Hitter', 'Outside Hitter (Left Wing)'),
		('Opposite', 'Opposite (Right Wing)'),
		('Middle Blocker', 'Middle Blocker'),
		('Libero', 'Libero'),
		('Coach', 'Coach'),
	]
	
	name = models.CharField(max_length=100)
	date_joined = models.DateField()
	position = models.CharField(max_length=50, choices=POSITION_CHOICES)
	salary = models.DecimalField(max_digits=10, decimal_places=2)
	contact_person = models.CharField(max_length=100)

	def __str__(self):
		return self.name

class Question(models.Model):
	question_text = models.CharField(max_length=200)
	pub_date = models.DateTimeField('date published')

class Choice(models.Model):
	question = models.ForeignKey(Question, on_delete=models.CASCADE)
	choice_text = models.CharField(max_length=200)
	votes = models.IntegerField(default=0)
from django.db import models

# Create your models here.
