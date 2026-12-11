using {{ cookiecutter.module_name }}
using Test

@testset "Package loads" begin
    @test nameof({{ cookiecutter.module_name }}) === :{{ cookiecutter.module_name }}
end
