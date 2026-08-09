import 'dart:convert';
import 'package:flutter/services.dart';

class RobboBrain {
  List<Map<String, dynamic>> places = [];

  Future<void> loadPlaces() async {
    final jsonString =
        await rootBundle.loadString('assets/data/berlin_places.json');

    final List<dynamic> data = jsonDecode(jsonString);

    places = data
        .map((e) => Map<String, dynamic>.from(e))
        .toList();
  }

  String search(String query) {
    query = query.toLowerCase().trim();

    final results = places.where((place) {
      final tags = (place['tags'] as List<dynamic>? ?? []).join(' ');

      final text =
          "${place['name']} "
          "${place['category']} "
          "${place['description']} "
          "$tags";

      return text.toLowerCase().contains(query);
    }).toList();

    if (results.isEmpty) {
      return "Sorry, I couldn't find any place matching \"$query\".";
    }

    String answer = "";

    for (final place in results) {
      answer +=
          "📍 ${place['name']}\n"
          "🏷 Category: ${place['category']}\n"
          "💶 Budget: ${place['budget']}\n"
          "⭐ Rating: ${place['rating']}\n"
          "⏱ Time: ${place['time']} hour(s)\n"
          "📝 ${place['description']}\n\n";
    }

    return answer;
  }
}