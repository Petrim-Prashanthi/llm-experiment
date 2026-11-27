from src.providers.gemini_provider import generate_response as gemini_response
from src.providers.groq_provider import generate_response as groq_response
import time
from src.metrics import calculate_cost, evaluate_quality
from src.config import gemini_input_price, gemini_output_price, groq_input_price, groq_output_price


def run_experiment(prompt):
        gemini_result = None
        gemini_input_tokens = None
        gemini_output_tokens = None
        gemini_time = None
        gemini_quality_score = None
        try:
                start_time = time.time()
                gemini_result,gemini_input_tokens,gemini_output_tokens = gemini_response(prompt)
                end_time = time.time()
                gemini_time = end_time - start_time
                gemini_status = "success"
        except Exception as e:
                print(f"Gemini API Error: {e}")
                gemini_status = "failure"
        
        groq_result = None
        groq_input_tokens = None
        groq_output_tokens = None
        groq_time = None
        groq_quality_score = None
        
        try:
                start_time = time.time()
                groq_result,groq_input_tokens,groq_output_tokens = groq_response(prompt)
                end_time = time.time()
                groq_time = end_time - start_time
                groq_status = "success"
        except Exception as e:
                print(f"Groq API Error: {e}")
                groq_status = "failure"

        if gemini_status == "success":
               
                gemini_cost = calculate_cost(
                        gemini_input_tokens,
                        gemini_output_tokens,
                        gemini_input_price,
                        gemini_output_price
                        )
        else:
                gemini_cost = None
        

        if groq_status == "success":
                
                groq_cost = calculate_cost(
                        groq_input_tokens,
                        groq_output_tokens,
                        groq_input_price,
                        groq_output_price
                )
        else:
                groq_cost = None

        return gemini_result,gemini_input_tokens,gemini_output_tokens,groq_result,groq_input_tokens,groq_output_tokens,gemini_time, groq_time, gemini_cost, groq_cost,gemini_status, groq_status,gemini_quality_score, groq_quality_score
    
       

        return gemini_result,gemini_input_tokens,gemini_output_tokens,groq_result,groq_input_tokens,groq_output_tokens,gemini_time, groq_time, gemini_cost, groq_cost
    