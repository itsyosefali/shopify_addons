import frappe

def get_context(context):
    """
    Context for Shopify Login Page
    This is a demo testing page for Huloolya Company
    """
    context.no_cache = 1
    context.show_sidebar = False
    
    # Page metadata
    context.title = "Huloolya - Shopify Integration Login"
    context.description = "Demo testing environment for Shopify integration by Huloolya Company"
    
    # Custom meta tags for better SEO and sharing
    context.metatags = {
        "og:title": "Huloolya - Shopify Integration",
        "og:description": "Demo testing environment for Shopify integration",
        "og:type": "website",
    }
    
    return context

