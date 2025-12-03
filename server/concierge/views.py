from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from .models import Shop
import difflib

class ChatView(APIView):
    def post(self, request):
        user_message = request.data.get('message', '').lower()
        
        if not user_message:
            return Response({"error": "Message is required"}, status=status.HTTP_400_BAD_REQUEST)
            
        # 1. Tokenize and clean user message
        # Remove common stopwords to focus on keywords
        stopwords = {'where', 'can', 'i', 'get', 'find', 'is', 'the', 'a', 'an', 'please', 'show', 'me', 'looking', 'for', 'want', 'need'}
        words = set(user_message.split())
        keywords = words - stopwords
        
        shops = set()
        
        # 2. Search Strategy
        if not keywords:
            # If only stopwords, try exact match just in case
            keywords = words

        for word in keywords:
            # A. Exact/Partial match on Name, Category, or Keywords
            matches = Shop.objects.filter(
                Q(name__icontains=word) |
                Q(category__icontains=word) |
                Q(keywords__icontains=word)
            )
            for shop in matches:
                shops.add(shop)
                
        # 3. Fuzzy Logic (if no direct matches found)
        if not shops:
            all_keywords = []
            keyword_map = {}
            
            for shop in Shop.objects.all():
                # Map shop name
                all_keywords.append(shop.name.lower())
                if shop.name.lower() not in keyword_map:
                    keyword_map[shop.name.lower()] = []
                keyword_map[shop.name.lower()].append(shop)
                
                # Map shop keywords
                for k in shop.get_keywords_list():
                    all_keywords.append(k)
                    if k not in keyword_map:
                        keyword_map[k] = []
                    keyword_map[k].append(shop)
            
            # Check each word in user query against all DB keywords
            for word in keywords:
                matches = difflib.get_close_matches(word, all_keywords, n=3, cutoff=0.6)
                for match in matches:
                    for shop in keyword_map.get(match, []):
                        shops.add(shop)
            
        # Convert set to list
        shops = list(shops)
        
        # Serialize results
        results = []
        for shop in shops:
            results.append({
                "id": shop.id,
                "name": shop.name,
                "category": shop.category,
                "location": shop.location,
                "description": shop.description,
                "map_url": shop.map_url
            })
            
        if results:
            count = len(results)
            if count == 1:
                msg = f"I found {results[0]['name']} for you!"
            else:
                msg = f"I found {count} places that match your request."
                
            response_data = {
                "message": msg,
                "shops": results, # Changed from 'shop' (single) to 'shops' (list)
                "type": "suggestion"
            }
        else:
            response_data = {
                "message": "I couldn't find anything matching that. Try asking about 'food', 'fashion', or 'sports'!",
                "shops": [],
                "type": "text"
            }
            
        return Response(response_data)
