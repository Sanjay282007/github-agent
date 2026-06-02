import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	JinaScrapeWebsiteTool,
	ScrapeElementFromWebsiteTool,
	ArxivPaperTool,
	FileReadTool
)






@CrewBase
class GithubCareerOptimizerCrew:
    """GithubCareerOptimizer crew"""

    
    @agent
    def github_data_collector(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["github_data_collector"],
            
            
            tools=[				JinaScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def repository_quality_analyzer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["repository_quality_analyzer"],
            
            
            tools=[				JinaScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def recruiter_assessment_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["recruiter_assessment_specialist"],
            
            
            tools=[				ScrapeElementFromWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def technology_stack_evaluator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["technology_stack_evaluator"],
            
            
            tools=[				ArxivPaperTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def profile_improvement_strategist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["profile_improvement_strategist"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def github_data_collection(self) -> Task:
        return Task(
            config=self.tasks_config["github_data_collection"],
            markdown=False,
            
            
        )
    
    @task
    def repository_quality_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["repository_quality_assessment"],
            markdown=False,
            
            
        )
    
    @task
    def technology_stack_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["technology_stack_analysis"],
            markdown=False,
            
            
        )
    
    @task
    def recruiter_readiness_evaluation(self) -> Task:
        return Task(
            config=self.tasks_config["recruiter_readiness_evaluation"],
            markdown=False,
            
            
        )
    
    @task
    def profile_improvement_plan(self) -> Task:
        return Task(
            config=self.tasks_config["profile_improvement_plan"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the GithubCareerOptimizer crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


