
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from skills.models import Skill
from roadmap.models import LearningRoadmap, RoadmapStep
from analyzer.models import SkillDependency, CareerRole
from progress.models import LearningProgress


def home(request):
    return render(request, 'index.html')


@login_required
def dashboard(request):

    user = request.user

    total_skills = Skill.objects.filter(user=user).count()

    beginner_skills = Skill.objects.filter(
        user=user, level='Beginner'
    ).count()

    intermediate_skills = Skill.objects.filter(
        user=user, level='Intermediate'
    ).count()

    advanced_skills = Skill.objects.filter(
        user=user, level='Advanced'
    ).count()

    total_roadmaps = LearningRoadmap.objects.filter(
        user=user
    ).count()

    active_roadmaps = LearningRoadmap.objects.filter(
        user=user, is_active=True
    ).count()

    total_steps = RoadmapStep.objects.filter(
        roadmap__user=user
    ).count()

    completed_steps = RoadmapStep.objects.filter(
        roadmap__user=user, status='Completed'
    ).count()

    total_progress = LearningProgress.objects.filter(
        user=user
    ).count()

    completed_progress = LearningProgress.objects.filter(
        user=user, status='Completed'
    ).count()

    learning_percentage = (
        round((completed_progress / total_progress) * 100)
        if total_progress > 0 else 0
    )

    total_careers = CareerRole.objects.count()

    total_dependencies = SkillDependency.objects.filter(
        skill__user=user
    ).count()

    context = {
        'total_skills': total_skills,
        'beginner_skills': beginner_skills,
        'intermediate_skills': intermediate_skills,
        'advanced_skills': advanced_skills,
        'total_roadmaps': total_roadmaps,
        'active_roadmaps': active_roadmaps,
        'total_steps': total_steps,
        'completed_steps': completed_steps,
        'total_progress': total_progress,
        'completed_progress': completed_progress,
        'learning_percentage': learning_percentage,
        'total_careers': total_careers,
        'total_dependencies': total_dependencies,
    }

    return render(request, 'dashboard.html', context)
