class AppUser {
  final int id;
  final String name;
  final String email;
  final int? age;
  final String? sport;

  AppUser({
    required this.id,
    required this.name,
    required this.email,
    this.age,
    this.sport,
  });

  factory AppUser.fromJson(Map<String, dynamic> json) {
    return AppUser(
      id: json['id'],
      name: json['name'],
      email: json['email'],
      age: json['age'],
      sport: json['sport'],
    );
  }
}
