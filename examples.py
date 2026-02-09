"""Advanced usage examples and analysis scripts."""
from chatbot import ComplaintChatbot
from data_loader import ComplaintsDataLoader
import json


class ComplaintAnalyzer:
    """Advanced analysis tools for complaints."""
    
    def __init__(self, chatbot: ComplaintChatbot):
        """Initialize analyzer with a chatbot instance."""
        self.chatbot = chatbot
        self.loader = ComplaintsDataLoader("data/raw/complaints.csv")
        self.loader.load_data()
    
    def get_complaint_statistics(self) -> dict:
        """Get statistics about complaints."""
        stats = self.loader.get_statistics()
        return stats
    
    def analyze_by_product(self) -> dict:
        """Analyze complaints by product category."""
        print("\nAnalyzing complaints by product category...")
        
        metadata = self.loader.get_complaints_with_metadata()
        product_complaints = {}
        
        for complaint, product in metadata:
            if product not in product_complaints:
                product_complaints[product] = []
            product_complaints[product].append(complaint)
        
        return {
            product: len(complaints) 
            for product, complaints in product_complaints.items()
        }
    
    def get_common_themes(self, num_themes: int = 5) -> dict:
        """Identify common complaint themes."""
        questions = [
            "What are the most common billing issues mentioned in complaints?",
            "What shipping or delivery problems do customers report?",
            "What product quality issues are complained about?",
            "What customer service issues are mentioned?",
            "What security or privacy concerns do customers have?"
        ]
        
        themes = {}
        for question in questions[:num_themes]:
            print(f"\nAnalyzing: {question}")
            answer = self.chatbot.answer_question(question, num_context=10)
            themes[question] = answer
        
        return themes
    
    def generate_summary_report(self) -> str:
        """Generate a comprehensive complaint summary report."""
        print("\nGenerating complaint analysis report...")
        
        question = """Based on all the customer complaints in our database, provide a comprehensive 
        summary of the main issues, their severity, and recommended actions. Include:
        1. Top complaint categories
        2. Common patterns
        3. Product categories most affected
        4. Recommended improvements
        """
        
        report = self.chatbot.answer_question(question, num_context=15, max_tokens=1000)
        return report
    
    def compare_products(self, products: list = None) -> str:
        """Compare complaint patterns across products."""
        if products is None:
            stats = self.get_complaint_statistics()
            products = stats.get('products', [])[:5]
        
        print(f"\nComparing complaints across: {products}")
        
        question = f"""Based on customer complaints, compare the issues with these products: {', '.join(products)}.
        For each product, summarize the main complaint types and severity."""
        
        comparison = self.chatbot.answer_question(question, num_context=10)
        return comparison


def example_1_basic_questions():
    """Example 1: Ask basic questions about complaints."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Questions")
    print("="*60)
    
    bot = ComplaintChatbot()
    
    questions = [
        "What are mostly customers complaining about?",
        "What are the most common issues with credit cards?",
        "What shipping problems do customers report?",
    ]
    
    for question in questions:
        print(f"\nQ: {question}")
        answer = bot.answer_question(question)
        print(f"A: {answer}\n")


def example_2_detailed_analysis():
    """Example 2: Detailed complaint analysis."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Detailed Analysis")
    print("="*60)
    
    bot = ComplaintChatbot()
    analyzer = ComplaintAnalyzer(bot)
    
    # Get statistics
    stats = analyzer.get_complaint_statistics()
    print("\nComplaint Statistics:")
    print(json.dumps(stats, indent=2))
    
    # Analyze by product
    print("\nComplaints by Product:")
    by_product = analyzer.analyze_by_product()
    for product, count in sorted(by_product.items(), key=lambda x: x[1], reverse=True):
        print(f"  {product}: {count} complaints")


def example_3_theme_extraction():
    """Example 3: Extract common themes."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Common Themes")
    print("="*60)
    
    bot = ComplaintChatbot()
    analyzer = ComplaintAnalyzer(bot)
    
    themes = analyzer.get_common_themes(num_themes=3)
    
    for question, answer in themes.items():
        print(f"\nQ: {question}")
        print(f"A: {answer}")


def example_4_comprehensive_report():
    """Example 4: Generate comprehensive report."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Comprehensive Report")
    print("="*60)
    
    bot = ComplaintChatbot()
    analyzer = ComplaintAnalyzer(bot)
    
    report = analyzer.generate_summary_report()
    print("\nCOMPLAINT ANALYSIS REPORT:")
    print(report)


def example_5_product_comparison():
    """Example 5: Compare products."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Product Comparison")
    print("="*60)
    
    bot = ComplaintChatbot()
    analyzer = ComplaintAnalyzer(bot)
    
    comparison = analyzer.compare_products()
    print("\nPRODUCT COMPARISON:")
    print(comparison)


if __name__ == "__main__":
    import sys
    
    examples = {
        "1": example_1_basic_questions,
        "2": example_2_detailed_analysis,
        "3": example_theme_extraction,
        "4": example_4_comprehensive_report,
        "5": example_5_product_comparison,
    }
    
    if len(sys.argv) > 1 and sys.argv[1] in examples:
        examples[sys.argv[1]]()
    else:
        print("Advanced Examples for Complaint Chatbot")
        print("\nUsage: python examples.py <example_number>")
        print("\nAvailable examples:")
        print("  1 - Basic Questions")
        print("  2 - Detailed Analysis")
        print("  3 - Common Themes")
        print("  4 - Comprehensive Report")
        print("  5 - Product Comparison")
        print("\nExample: python examples.py 1")
