from django.core.management.base import BaseCommand
from chatterbot import ChatBot
from chatterbot.ext.django_chatterbot import settings
from chatterbot.trainers import ListTrainer, ChatterBotCorpusTrainer
from langdetect import detect

class Command(BaseCommand):
    help = "Training the chatbot"

    def detect_language(self, text):
        try:
            return detect(text)  # 'en', 'fr', 'rw' (Kinyarwanda)
        except Exception as e:
            return 'en'  # Default to English if language detection fails

    def handle(self, *args, **options):
        try:
            # Initialize the chatbot
            chatterbot = ChatBot(**settings.CHATTERBOT)
            trainer = ListTrainer(chatterbot)
            
            trainer.train([
               # Greetings
    "Hello", "Hi there!",
    "How are you doing?", "I'm doing great, thank you!",
    "Comment allez-vous?", "je vais bien, merci!!",
    "So can you help me get clarifications", "I'd be glad to help, what's the matter?",
    "Thanks", "No problem!", "You are most welcome!"
    "Merci", "Je vous en prie!",
    "J'ai un soucis", "Comment puis-je vous aider?"
    "Muraho", "Muraho neza!",
    "Amakuru?", "Ni meza, murakoze!", 
    
    # Orders and Shipping
   "Where is my order?", "Please provide your order number, and I will check the status.",
    "When will my order arrive?", "Your order should arrive within 3-5 business days.",
    "Can I change the delivery address for my order?", "Unfortunately, we cannot change the delivery address once the order is processed.",
    "Can I cancel my order?", "If your order hasn't shipped yet, we can help you cancel it. Please provide your order number.",
    "Why is my order delayed?", "We apologize for the delay. It could be due to shipping carrier issues. We are working to resolve it as soon as possible.",
    "How can I track my order?", "You can track your order by using the tracking number provided in the shipment confirmation email.",
    "Can I add items to an existing order?", "Unfortunately, once an order is placed, we are unable to modify it. You may place a new order for any additional items.",
    "Why was my order split into multiple shipments?", "If your items are coming from different warehouses or locations, they may be shipped separately.",

    # Returns and Refunds
    "What is your return policy?", "You can return items within 30 days of purchase.",
    "How do I return an item?", "You can return an item by following the instructions on our returns page.",
    "When will I get my refund?", "Refunds are processed within 7-10 business days after the return is received.",
    "Can I return a sale item?", "Sale items are eligible for return only if they are unworn, unused, and still in original condition with tags attached.",
    "Do you offer exchanges?", "We currently do not offer exchanges, but you can return the item for a refund and place a new order for the desired item.",
    "How do I get a refund for a gift?", "Refunds for gift purchases are processed to the original payment method. If you would like a store credit, please contact customer service.",
    
    # Account and Security
    "How do I reset my password?", "You can reset your password by clicking on 'Forgot Password' on the login page.",
    "Can I change my email address?", "Yes, you can update your email address in your account settings.",
    "How do I update my payment method?", "To update your payment method, go to 'Payment Methods' in your account settings.",
    "Can I delete my account?", "You can request to delete your account by contacting customer support.",
    "How do I verify my account?", "You can verify your account by following the email verification link sent to your registered email address.",
    
    # Product Information
    "Do you have this product in stock?", "You can check product availability on the product page.",
    "How can I check the size of a product?", "Product sizes are listed on the product description page.",
    "Can I get a warranty for this product?", "Yes, this product comes with a one-year warranty.",
    "Is this product available in other colors?", "Please check the product page for color options available.",
    "Is this product available in my country?", "Please check if the product is available for delivery to your location on the product page.",
    
    # Shipping and Payment
    "What shipping methods do you offer?", "We offer standard, express, and next-day shipping.",
    "Do you accept PayPal as a payment method?", "Yes, we accept PayPal and all major credit cards.",
    "Is there a fee for express shipping?", "Yes, express shipping incurs an additional charge.",
    "Do you ship internationally?", "Yes, we offer international shipping to select countries. Please check the shipping options on the checkout page.",
    "What should I do if my payment fails?", "Please check your payment details and try again. If the issue persists, contact customer support for further assistance.",
    
    # Customer Support
    "How do I contact customer support?", "You can contact us via email, live chat, or by calling our support number.",
    "Can you help me with my order?", "Yes, please provide your order number and I'll assist you.",
    "I need assistance with my account, can you help?", "Of course! Please tell me what issue you're facing with your account.",
    "What should I do if I receive a damaged product?", "We apologize for the inconvenience. Please contact customer support with a photo of the damaged product and your order number for further assistance.",
    "Can I speak with a supervisor?", "I will escalate your request to a supervisor who will get back to you shortly.",
    
    # Discounts and Promotions
    "Are there any discounts available?", "We have seasonal discounts and occasional promotions. Check our homepage for current offers.",
    "How can I apply a promo code?", "Enter your promo code at checkout to apply the discount.",
    "Do you offer student discounts?", "Yes, we offer a 10% student discount. Please verify your student status in your account settings.",
    "Can I use multiple promo codes?", "Currently, only one promo code can be applied per order.",
    "Do you have Black Friday/Cyber Monday deals?", "Yes, we offer special deals during these events. Be sure to check our homepage for the latest promotions.",
    
    # French Responses (to be translated manually)
    "Où est ma commande ?", "Veuillez fournir votre numéro de commande, et je vérifierai l'état.",
    "Quand ma commande arrivera-t-elle ?", "Votre commande devrait arriver dans les 3-5 jours ouvrables.",
    "Puis-je changer l'adresse de livraison de ma commande ?", "Malheureusement, nous ne pouvons pas changer l'adresse de livraison une fois la commande traitée.",
    "Quelle est votre politique de retour ?", "Vous pouvez retourner les articles dans les 30 jours suivant l'achat.",
    "Comment retourner un article ?", "Vous pouvez retourner un article en suivant les instructions sur notre page de retours.",
    "Quand vais-je recevoir mon remboursement ?", "Les remboursements sont traités dans les 7-10 jours ouvrables après la réception du retour.",
    "Comment réinitialiser mon mot de passe ?", "Vous pouvez réinitialiser votre mot de passe en cliquant sur 'Mot de passe oublié' sur la page de connexion.",
    "Puis-je changer mon adresse e-mail ?", "Oui, vous pouvez mettre à jour votre adresse e-mail dans les paramètres de votre compte.",
    "Comment mettre à jour mon mode de paiement ?", "Pour mettre à jour votre mode de paiement, allez dans 'Méthodes de paiement' dans les paramètres de votre compte.",
    "Avez-vous ce produit en stock ?", "Vous pouvez vérifier la disponibilité du produit sur la page produit.",
    "Comment puis-je vérifier la taille d'un produit ?", "Les tailles des produits sont indiquées sur la page de description du produit.",
    "Puis-je obtenir une garantie pour ce produit ?", "Oui, ce produit est couvert par une garantie d'un an.",
    "Quels modes de livraison proposez-vous ?", "Nous proposons une livraison standard, express et en next-day.",
    "Acceptez-vous PayPal comme moyen de paiement ?", "Oui, nous acceptons PayPal et toutes les cartes de crédit principales.",
    "Y a-t-il des frais pour la livraison express ?", "Oui, la livraison express entraîne des frais supplémentaires.",
    "Comment contacter le service client ?", "Vous pouvez nous contacter par e-mail, chat en direct ou par téléphone.",
    "Pouvez-vous m'aider avec ma commande ?", "Oui, veuillez fournir votre numéro de commande et je vous aiderai.",
    "J'ai besoin d'aide pour mon compte, pouvez-vous m'aider ?", "Bien sûr ! Dites-moi quel problème vous rencontrez avec votre compte.",
    "Y a-t-il des réductions disponibles ?", "Nous avons des réductions saisonnières et des promotions occasionnelles. Consultez notre page d'accueil pour connaître les offres actuelles.",
    "Comment appliquer un code promo ?", "Entrez votre code promo lors de la validation de votre commande pour appliquer la réduction.",
    "Offrez-vous des réductions pour les étudiants ?", "Oui, nous offrons une réduction de 10 % pour les étudiants. Veuillez vérifier votre statut étudiant dans les paramètres de votre compte."
            ])

            corpus_trainer = ChatterBotCorpusTrainer(chatterbot)
            corpus_trainer.train("chatterbot.corpus.english")
            corpus_trainer.train("chatterbot.corpus.french") 
            
            self.stdout.write(self.style.SUCCESS("Training successful!"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Training failed: {str(e)}"))
