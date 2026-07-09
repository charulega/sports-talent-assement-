import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

import '../utils/app_config.dart';
import '../models/user.dart';
import '../models/assessment.dart';

class ApiException implements Exception {
  final String message;
  ApiException(this.message);
  @override
  String toString() => message;
}

class ApiService {
  final String? token;

  ApiService({this.token});

  Map<String, String> get _headers => {
        "Content-Type": "application/json",
        if (token != null) "Authorization": "Bearer $token",
      };

  // ---------------------------------------------------------------------
  // Auth
  // ---------------------------------------------------------------------

  Future<Map<String, dynamic>> register({
    required String name,
    required String email,
    required String password,
    int? age,
    String? sport,
  }) async {
    final res = await http.post(
      Uri.parse("${AppConfig.baseUrl}/auth/register"),
      headers: _headers,
      body: jsonEncode({
        "name": name,
        "email": email,
        "password": password,
        if (age != null) "age": age,
        if (sport != null) "sport": sport,
      }),
    );
    return _handle(res);
  }

  Future<Map<String, dynamic>> login({
    required String email,
    required String password,
  }) async {
    final res = await http.post(
      Uri.parse("${AppConfig.baseUrl}/auth/login"),
      headers: _headers,
      body: jsonEncode({"email": email, "password": password}),
    );
    return _handle(res);
  }

  Future<AppUser> getMe() async {
    final res = await http.get(
      Uri.parse("${AppConfig.baseUrl}/auth/me"),
      headers: _headers,
    );
    return AppUser.fromJson(_handle(res));
  }

  // ---------------------------------------------------------------------
  // Assessments
  // ---------------------------------------------------------------------

  Future<Assessment> uploadAssessment({
    required File videoFile,
    required String assessmentType,
    double athleteHeightCm = 170.0,
  }) async {
    final uri = Uri.parse(AppConfig.baseUrl + "/assessments");
    final request = http.MultipartRequest("POST", uri);
    request.headers["Authorization"] = "Bearer $token";
    request.fields["assessment_type"] = assessmentType;
    request.fields["athlete_height_cm"] = athleteHeightCm.toString();
    request.files.add(await http.MultipartFile.fromPath("video", videoFile.path));

    final streamedResponse = await request.send();
    final res = await http.Response.fromStream(streamedResponse);
    return Assessment.fromJson(_handle(res));
  }

  Future<List<Assessment>> listAssessments() async {
    final res = await http.get(
      Uri.parse("${AppConfig.baseUrl}/assessments"),
      headers: _headers,
    );
    final data = _handleList(res);
    return data.map((e) => Assessment.fromJson(e)).toList();
  }

  Future<Assessment> getAssessment(int id) async {
    final res = await http.get(
      Uri.parse("${AppConfig.baseUrl}/assessments/$id"),
      headers: _headers,
    );
    return Assessment.fromJson(_handle(res));
  }

  Future<List<LeaderboardEntry>> getLeaderboard(String assessmentType) async {
    final res = await http.get(
      Uri.parse(
          "${AppConfig.baseUrl}/assessments/leaderboard?assessment_type=$assessmentType"),
      headers: _headers,
    );
    final data = _handleList(res);
    return data.map((e) => LeaderboardEntry.fromJson(e)).toList();
  }

  // ---------------------------------------------------------------------
  // Helpers
  // ---------------------------------------------------------------------

  Map<String, dynamic> _handle(http.Response res) {
    final body = res.body.isNotEmpty ? jsonDecode(res.body) : {};
    if (res.statusCode >= 200 && res.statusCode < 300) {
      return body as Map<String, dynamic>;
    }
    throw ApiException(body["error"] ?? "Something went wrong (${res.statusCode})");
  }

  List<dynamic> _handleList(http.Response res) {
    final body = res.body.isNotEmpty ? jsonDecode(res.body) : [];
    if (res.statusCode >= 200 && res.statusCode < 300) {
      return body as List<dynamic>;
    }
    throw ApiException("Something went wrong (${res.statusCode})");
  }
}
