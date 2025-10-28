import frappe
from frappe import _

no_cache = 1

def get_context(context):
    """
    Context for Custom Shopify Login Page - Huloolya Company
    Overrides the default Frappe login page
    """
    context.no_cache = 1
    
    # Redirect if already logged in
    if frappe.session.user != "Guest":
        frappe.local.flags.redirect_location = "/app"
        raise frappe.Redirect
    
    # Page metadata
    context.title = _("Huloolya - Shopify Integration Login")
    context.description = _("Demo testing environment for Shopify integration by Huloolya Company")
    
    # Login page specific context
    context.for_test = 'login'
    context.disable_signup = frappe.utils.cint(
        frappe.db.get_single_value("Website Settings", "disable_signup")
    )
    
    # Social login providers (if configured)
    try:
        from frappe.utils.oauth import get_oauth2_providers
        providers = get_oauth2_providers()
        context.social_login = providers if providers else None
    except:
        context.social_login = None
    
    # Custom meta tags
    context.metatags = {
        "og:title": "Huloolya - Shopify Integration",
        "og:description": "Demo testing environment for Shopify integration",
        "og:type": "website",
    }
    
    return context

