import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../models/user.dart';
import '../services/api_service.dart';

class AuthProvider extends ChangeNotifier {
  String? _token;
  AppUser? _user;
  bool _loading = true;

  String? get token => _token;
  AppUser? get user => _user;
  bool get isLoading => _loading;
  bool get isAuthenticated => _token != null;

  ApiService get api => ApiService(token: _token);

  AuthProvider() {
    _restoreSession();
  }

  Future<void> _restoreSession() async {
    final prefs = await SharedPreferences.getInstance();
    _token = prefs.getString("auth_token");
    if (_token != null) {
      try {
        _user = await ApiService(token: _token).getMe();
      } catch (_) {
        await logout();
      }
    }
    _loading = false;
    notifyListeners();
  }

  Future<void> _persistToken(String token) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString("auth_token", token);
  }

  Future<void> login(String email, String password) async {
    final data = await ApiService().login(email: email, password: password);
    _token = data["token"];
    _user = AppUser.fromJson(data["user"]);
    await _persistToken(_token!);
    notifyListeners();
  }

  Future<void> register({
    required String name,
    required String email,
    required String password,
    int? age,
    String? sport,
  }) async {
    final data = await ApiService().register(
      name: name,
      email: email,
      password: password,
      age: age,
      sport: sport,
    );
    _token = data["token"];
    _user = AppUser.fromJson(data["user"]);
    await _persistToken(_token!);
    notifyListeners();
  }

  Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove("auth_token");
    _token = null;
    _user = null;
    notifyListeners();
  }
}
