from django.core.management.base import BaseCommand
from processes.models import Agent
import secrets

class Command(BaseCommand):
    help = "Create or update an Agent with hostname and random API key"

    def add_arguments(self, parser):
        parser.add_argument("--hostname", required=True, help="Hostname for the agent")
        parser.add_argument("--api-key", default=None, help="Optional fixed API key")

    def handle(self, *args, **opts):
        hostname = opts["hostname"]
        api_key = opts["api_key"] or secrets.token_urlsafe(24)
        
        obj, created = Agent.objects.update_or_create(
            hostname=hostname, 
            defaults={"api_key": api_key}
        )
        
        self.stdout.write(self.style.SUCCESS(f"{'Created' if created else 'Updated'} agent {hostname}"))
        self.stdout.write(self.style.SUCCESS(f"API KEY: {obj.api_key}"))
